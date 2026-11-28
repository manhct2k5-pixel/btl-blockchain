/*==============================================================================
  02_build_dataset.do — Construct the vote-level analysis dataset

  Reproduces the analysis dataset used in the published manuscript, starting
  from the imported raw files. Each observation is a voter-proposal pair.

  Input:  data/processed/votes.dta, proposals.dta, mana_valueusd.dta
  Output: data/processed/dcl_vote_level.dta

  Paths are relative to the package root: run via run_all.do, or set the
  working directory to the package folder before running this file alone.
==============================================================================*/

version 18
clear all
set more off
set sortseed 12345

**# Merge votes with proposals
use "data/processed/votes.dta", clear

merge m:1 snapshotid using "data/processed/proposals.dta"
drop if _merge == 1
drop if _merge == 2
drop _merge
drop if created == ""

**# Numeric identifiers
egen double propid = group(proposalid)
format propid %16.0f
drop proposalid

egen double voterid = group(member)
format voterid %16.0f
drop member

egen authoraddress = group(author)
drop author

**# Encode proposal status and type
drop if status == "active"
encode status, gen(outcome)
drop status
drop title

encode type, gen(proposaltype)

**# Parse timestamps
replace created = regexr(created, "T", " ")
replace created = regexr(created, ".000Z", "")
gen creationdatetime = clock(created, "YMDhms")
format creationdatetime %tc
drop created

gen votedate = dofc(creationdatetime)
format votedate %td

replace started = regexr(started, "T", " ")
replace started = regexr(started, "Z", "")
gen startdate = clock(started, "YMDhms")
format startdate %tc
drop started

replace ended = regexr(ended, "T", " ")
replace ended = regexr(ended, "Z", "")
gen enddate = clock(ended, "YMDhms")
format enddate %tc
drop ended

gen startday = dofc(startdate)
format startday %td
gen endday = dofc(enddate)
format endday %td
gen proposalduration = endday - startday

**# Hourly time variables and voting delay
gen starthour = floor(startdate / (60*60*1000))
gen endhour   = floor(enddate   / (60*60*1000))
gen hourtime  = floor(creationdatetime / (60*60*1000))

gen relativetime_hour = (hourtime - starthour) / (endhour - starthour)
replace relativetime_hour = min(max(relativetime_hour, 0), 1)

**# Vote choice
gen yes = choice == 1
gen no  = choice >= 2
drop if choice > 2
gen yesvp = (yes == 1) * totalvp
gen novp  = (no  == 1) * totalvp

**# Hourly vote index within proposal
preserve
keep propid hourtime
duplicates drop
sort propid hourtime
by propid: gen hourly_index = _n - 1
save "data/processed/hourly_index.dta", replace
restore

merge m:1 propid hourtime using "data/processed/hourly_index.dta", nogen
gen lognumbervote = log(hourly_index + 1)

**# VP-based leading outcome (cumulative hourly VP, lagged one hour)
// the leading outcome excludes the focal hour, so it is not mechanically
// determined by the voter's own action
sort propid hourtime voterid

preserve
keep propid hourtime yesvp novp
collapse (sum) yesvp_hour = yesvp novp_hour = novp, by(propid hourtime)

sort propid hourtime
by propid: gen cumyesvp_hour = sum(yesvp_hour)
by propid: gen cumnovp_hour  = sum(novp_hour)

by propid: gen lagcumyesvp = cumyesvp_hour[_n-1]
by propid: gen lagcumnovp  = cumnovp_hour[_n-1]

replace lagcumyesvp = 0 if missing(lagcumyesvp)
replace lagcumnovp  = 0 if missing(lagcumnovp)

save "data/processed/vp_hourly.dta", replace
restore

merge m:1 propid hourtime using "data/processed/vp_hourly.dta", nogen

gen leading = .
replace leading = 1 if lagcumyesvp > lagcumnovp
replace leading = 0 if lagcumnovp  > lagcumyesvp

gen sameasleading = (yes == leading)
drop if lagcumyesvp == 0 & lagcumnovp == 0   // first-hour votes: leading outcome undefined

**# Decomposed alignment outcomes (Table 5)
gen yeswithleadingyes = (yes == 1) * (leading == 1)
gen yeswithleadingno  = (yes == 1) * (leading == 0)
gen nowithleadingyes  = (no  == 1) * (leading == 1)
gen nowithleadingno   = (no  == 1) * (leading == 0)

**# Control variables
gen thresholdmet = lagcumyesvp >= threshold
gen absdiff      = abs(lagcumyesvp - lagcumnovp)
gen logabsdiff   = log(abs(lagcumyesvp - lagcumnovp) + 1)

// propid breaks ties for voters with several votes in the same hour, so the
// vote sequence is deterministic across machines and runs
sort voterid hourtime propid
by voterid: gen voterhistory = _n - 1
by voterid hourtime: egen maxvoterhistory = max(voterhistory)
gen logvoterhistory = log(maxvoterhistory + 1)

gen personalvp     = manavp + namesvp + landvp + l1wearablesvp
gen ratiodelegated = delegatedvp / totalvp

gen logtotalvp     = log(totalvp + 1)
gen logmanavp      = log(manavp + 1)
gen lognamesvp     = log(namesvp + 1)
gen loglandvp      = log(landvp + 1)
gen logdelegatedvp = log(delegatedvp + 1)
gen logpersonalvp  = log(personalvp + 1)
gen logwearablevp  = log(l1wearablesvp + 1)

**# Merge MANA market price
merge m:1 votedate using "data/processed/mana_valueusd.dta"
drop if _merge == 2
drop _merge volume
gen logmanavalue = log(close + 1)

gen month = mofd(votedate)
format month %tm

gen quarter = qofd(votedate)
format quarter %tq

**# Keep binding proposal types only
gen bindingaction = proposaltype==1 | proposaltype==2 | proposaltype==5 | proposaltype==7 | proposaltype==6 | proposaltype==4
gen non_binding   = proposaltype==8 | proposaltype==3
drop if bindingaction == 0

gen threshold_hit = (lagcumyesvp < threshold & cumyesvp_hour >= threshold)

**# Variable labels
label var leading            "VP-Based Leading Outcome"
label var sameasleading      "SupportsLeadingOutcome"
label var logdelegatedvp     "DelegatedVP"
label var logpersonalvp      "PersonalVP"
label var relativetime_hour  "VotingDelay"
label var logvoterhistory    "VoterExperience"
label var thresholdmet       "ThresholdMet"
label var logmanavalue       "ManaValue"
label var logabsdiff         "VoteMargin"
label var close              "MANA price (USD)"

save "data/processed/dcl_vote_level.dta", replace

di "Observations in analysis dataset: " _N
