/*==============================================================================
  03_tables.do — All tables in the published manuscript (Tables 1-7)

  Every section is self-contained: it loads the analysis dataset, builds any
  variables it needs, runs its models, and writes its output file. Any section
  can be run on its own after 02_build_dataset.do has been run once.

  Input:  data/processed/dcl_vote_level.dta
  Output: output/tables/  (one file per table)

  Estimation sample note: reghdfe drops singleton groups, so the estimation
  sample in Tables 3-5 is 30,765 of the 32,085 binding votes. Tables 6-7 use
  the 24,842 votes for which a non-overlapping lag is defined.

  Paths are relative to the package root: run via run_all.do, or set the
  working directory to the package folder before running this file alone.
==============================================================================*/

version 18
clear all
set more off
set sortseed 12345

**# Table 1 — Descriptive statistics
use "data/processed/dcl_vote_level.dta", clear

outreg2 using "output/tables/Table1_descriptive_statistics.doc", ///
    replace sum(log) dec(2) label ///
    keep(sameasleading delegatedvp personalvp relativetime_hour ///
         voterhistory thresholdmet absdiff close) ///
    title("Table 1: Descriptive Statistics")

**# Table 2 — Pairwise correlations for key variables
use "data/processed/dcl_vote_level.dta", clear

asdoc pwcorr sameasleading logdelegatedvp logpersonalvp relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff, ///
    star(all) save(output/tables/Table2_correlations.doc) replace

**# Table 3 — Main results (SupportsLeadingOutcome)
// Column 1: DelegatedVP and PersonalVP only
// Column 2: adds time-varying controls
// Column 3: full model (H1a)
// Column 4: DelegatedVP x VoteMargin interaction (H1b)
use "data/processed/dcl_vote_level.dta", clear

eststo clear

eststo c1: reghdfe sameasleading ///
    logdelegatedvp logpersonalvp ///
    if bindingaction == 1, ///
    absorb(propid voterid) vce(robust) nocon

eststo c2: reghdfe sameasleading ///
    logdelegatedvp logpersonalvp c.relativetime_hour logvoterhistory thresholdmet ///
    if bindingaction == 1, ///
    absorb(propid voterid) vce(robust) nocon

eststo c3: reghdfe sameasleading ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1, ///
    absorb(propid voterid) vce(robust) nocon

eststo c4: reghdfe sameasleading ///
    c.logdelegatedvp##c.logabsdiff logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue ///
    if bindingaction == 1, ///
    absorb(propid voterid) vce(robust) nocon

esttab c1 c2 c3 c4 using "output/tables/Table3_main_results.rtf", ///
    starlevel(* 0.1 ** 0.05 *** 0.01) ///
    cells(b(star fmt(4)) se(par fmt(4))) ///
    legend label varlabels(_cons Constant) ///
    order(logdelegatedvp logpersonalvp relativetime_hour logvoterhistory thresholdmet logmanavalue logabsdiff) ///
    stats(N r2 r2_a r2_within, fmt(0 3 3 3) labels("Observations" "R-squared" "Adjusted R-squared" "Within R-squared")) ///
    mtitles("No controls" "+ Controls" "Full model" "Interaction") replace

// marginal effect of DelegatedVP at percentiles of VoteMargin (cited in text)
margins, dydx(logdelegatedvp) at((p25) logabsdiff) at((p50) logabsdiff) at((p75) logabsdiff)

**# Table 4 — Voting delay as mediator (H2)
// VoteMargin and ThresholdMet are intentionally excluded: both are generated
// by the voting process itself and are therefore endogenous to vote timing
use "data/processed/dcl_vote_level.dta", clear

eststo clear

eststo med1: reghdfe relativetime_hour ///
    c.logdelegatedvp c.logpersonalvp ///
    c.logpersonalvp#c.logdelegatedvp ///
    logvoterhistory logmanavalue ///
    if bindingaction == 1, ///
    absorb(voterid propid) vce(robust) nocon

esttab med1 using "output/tables/Table4_mediation.rtf", ///
    starlevel(* 0.1 ** 0.05 *** 0.01) ///
    cells(b(star fmt(4)) se(par fmt(4))) ///
    legend label varlabels(_cons Constant) ///
    stats(N r2 r2_a r2_within, fmt(0 3 3 3) labels("Observations" "R-squared" "Adjusted R-squared" "Within R-squared")) ///
    mtitles("VotingDelay") replace

// Sobel (1982) test of the indirect effect, cited in the text: path a is
// DelegatedVP -> VotingDelay (Table 4), path b is VotingDelay ->
// SupportsLeadingOutcome (Table 3, column 3)
scalar a_hat = _b[logdelegatedvp]
scalar a_se  = _se[logdelegatedvp]

qui reghdfe sameasleading ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1, ///
    absorb(propid voterid) vce(robust) nocon
scalar b_hat = _b[relativetime_hour]
scalar b_se  = _se[relativetime_hour]

di "Indirect effect (a x b) = " a_hat * b_hat
di "Sobel z = " (a_hat * b_hat) / sqrt(a_hat^2 * b_se^2 + b_hat^2 * a_se^2)
di "Two-sided p = " 2 * (1 - normal(abs((a_hat * b_hat) / sqrt(a_hat^2 * b_se^2 + b_hat^2 * a_se^2))))

**# Table 5 — Decomposition of voting alignment behavior
use "data/processed/dcl_vote_level.dta", clear

eststo clear

eststo yly: reghdfe yeswithleadingyes ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff, ///
    absorb(propid voterid) vce(robust) nocon

eststo yln: reghdfe yeswithleadingno ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff, ///
    absorb(propid voterid) vce(robust) nocon

eststo nln: reghdfe nowithleadingno ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff, ///
    absorb(propid voterid) vce(robust) nocon

eststo nly: reghdfe nowithleadingyes ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff, ///
    absorb(propid voterid) vce(robust) nocon

esttab yly yln nln nly using "output/tables/Table5_decomposition.rtf", ///
    starlevel(* 0.1 ** 0.05 *** 0.01) ///
    cells(b(star fmt(4)) se(par fmt(4))) ///
    legend label varlabels(_cons Constant) ///
    stats(N r2 r2_a r2_within, fmt(0 3 3 3) labels("Observations" "R-squared" "Adjusted R-squared" "Within R-squared")) ///
    mtitles("Yes|Yes lead" "Yes|No lead" "No|No lead" "No|Yes lead") replace

**# Tables 6 and 7 — Non-overlapping lagged VP and delegation change
// The lag comes from the voter's most recent PRIOR proposal that had already
// closed before the focal proposal opened, so it reflects a genuinely earlier
// governance period. Because ~78% of consecutive votes fall on overlapping
// proposals, a simple one-vote lag would not achieve this. The lag is searched
// back up to 20 prior votes, written out lag by lag.
// The sort includes propid as a tiebreaker so that voters with several votes
// in the same hour are ordered deterministically and results reproduce exactly.
use "data/processed/dcl_vote_level.dta", clear

sort voterid hourtime propid

gen lag_logdvp_nooverlap = .
gen lag_logpvp_nooverlap = .

by voterid: gen double end_lag1 = enddate[_n-1] if _n > 1
by voterid: gen dvp_lag1 = logdelegatedvp[_n-1] if _n > 1
by voterid: gen pvp_lag1 = logpersonalvp[_n-1] if _n > 1
replace lag_logdvp_nooverlap = dvp_lag1 if missing(lag_logdvp_nooverlap) & (end_lag1 < startdate) & !missing(end_lag1)
replace lag_logpvp_nooverlap = pvp_lag1 if missing(lag_logpvp_nooverlap) & (end_lag1 < startdate) & !missing(end_lag1)
drop end_lag1 dvp_lag1 pvp_lag1

by voterid: gen double end_lag2 = enddate[_n-2] if _n > 2
by voterid: gen dvp_lag2 = logdelegatedvp[_n-2] if _n > 2
by voterid: gen pvp_lag2 = logpersonalvp[_n-2] if _n > 2
replace lag_logdvp_nooverlap = dvp_lag2 if missing(lag_logdvp_nooverlap) & (end_lag2 < startdate) & !missing(end_lag2)
replace lag_logpvp_nooverlap = pvp_lag2 if missing(lag_logpvp_nooverlap) & (end_lag2 < startdate) & !missing(end_lag2)
drop end_lag2 dvp_lag2 pvp_lag2

by voterid: gen double end_lag3 = enddate[_n-3] if _n > 3
by voterid: gen dvp_lag3 = logdelegatedvp[_n-3] if _n > 3
by voterid: gen pvp_lag3 = logpersonalvp[_n-3] if _n > 3
replace lag_logdvp_nooverlap = dvp_lag3 if missing(lag_logdvp_nooverlap) & (end_lag3 < startdate) & !missing(end_lag3)
replace lag_logpvp_nooverlap = pvp_lag3 if missing(lag_logpvp_nooverlap) & (end_lag3 < startdate) & !missing(end_lag3)
drop end_lag3 dvp_lag3 pvp_lag3

by voterid: gen double end_lag4 = enddate[_n-4] if _n > 4
by voterid: gen dvp_lag4 = logdelegatedvp[_n-4] if _n > 4
by voterid: gen pvp_lag4 = logpersonalvp[_n-4] if _n > 4
replace lag_logdvp_nooverlap = dvp_lag4 if missing(lag_logdvp_nooverlap) & (end_lag4 < startdate) & !missing(end_lag4)
replace lag_logpvp_nooverlap = pvp_lag4 if missing(lag_logpvp_nooverlap) & (end_lag4 < startdate) & !missing(end_lag4)
drop end_lag4 dvp_lag4 pvp_lag4

by voterid: gen double end_lag5 = enddate[_n-5] if _n > 5
by voterid: gen dvp_lag5 = logdelegatedvp[_n-5] if _n > 5
by voterid: gen pvp_lag5 = logpersonalvp[_n-5] if _n > 5
replace lag_logdvp_nooverlap = dvp_lag5 if missing(lag_logdvp_nooverlap) & (end_lag5 < startdate) & !missing(end_lag5)
replace lag_logpvp_nooverlap = pvp_lag5 if missing(lag_logpvp_nooverlap) & (end_lag5 < startdate) & !missing(end_lag5)
drop end_lag5 dvp_lag5 pvp_lag5

by voterid: gen double end_lag6 = enddate[_n-6] if _n > 6
by voterid: gen dvp_lag6 = logdelegatedvp[_n-6] if _n > 6
by voterid: gen pvp_lag6 = logpersonalvp[_n-6] if _n > 6
replace lag_logdvp_nooverlap = dvp_lag6 if missing(lag_logdvp_nooverlap) & (end_lag6 < startdate) & !missing(end_lag6)
replace lag_logpvp_nooverlap = pvp_lag6 if missing(lag_logpvp_nooverlap) & (end_lag6 < startdate) & !missing(end_lag6)
drop end_lag6 dvp_lag6 pvp_lag6

by voterid: gen double end_lag7 = enddate[_n-7] if _n > 7
by voterid: gen dvp_lag7 = logdelegatedvp[_n-7] if _n > 7
by voterid: gen pvp_lag7 = logpersonalvp[_n-7] if _n > 7
replace lag_logdvp_nooverlap = dvp_lag7 if missing(lag_logdvp_nooverlap) & (end_lag7 < startdate) & !missing(end_lag7)
replace lag_logpvp_nooverlap = pvp_lag7 if missing(lag_logpvp_nooverlap) & (end_lag7 < startdate) & !missing(end_lag7)
drop end_lag7 dvp_lag7 pvp_lag7

by voterid: gen double end_lag8 = enddate[_n-8] if _n > 8
by voterid: gen dvp_lag8 = logdelegatedvp[_n-8] if _n > 8
by voterid: gen pvp_lag8 = logpersonalvp[_n-8] if _n > 8
replace lag_logdvp_nooverlap = dvp_lag8 if missing(lag_logdvp_nooverlap) & (end_lag8 < startdate) & !missing(end_lag8)
replace lag_logpvp_nooverlap = pvp_lag8 if missing(lag_logpvp_nooverlap) & (end_lag8 < startdate) & !missing(end_lag8)
drop end_lag8 dvp_lag8 pvp_lag8

by voterid: gen double end_lag9 = enddate[_n-9] if _n > 9
by voterid: gen dvp_lag9 = logdelegatedvp[_n-9] if _n > 9
by voterid: gen pvp_lag9 = logpersonalvp[_n-9] if _n > 9
replace lag_logdvp_nooverlap = dvp_lag9 if missing(lag_logdvp_nooverlap) & (end_lag9 < startdate) & !missing(end_lag9)
replace lag_logpvp_nooverlap = pvp_lag9 if missing(lag_logpvp_nooverlap) & (end_lag9 < startdate) & !missing(end_lag9)
drop end_lag9 dvp_lag9 pvp_lag9

by voterid: gen double end_lag10 = enddate[_n-10] if _n > 10
by voterid: gen dvp_lag10 = logdelegatedvp[_n-10] if _n > 10
by voterid: gen pvp_lag10 = logpersonalvp[_n-10] if _n > 10
replace lag_logdvp_nooverlap = dvp_lag10 if missing(lag_logdvp_nooverlap) & (end_lag10 < startdate) & !missing(end_lag10)
replace lag_logpvp_nooverlap = pvp_lag10 if missing(lag_logpvp_nooverlap) & (end_lag10 < startdate) & !missing(end_lag10)
drop end_lag10 dvp_lag10 pvp_lag10

by voterid: gen double end_lag11 = enddate[_n-11] if _n > 11
by voterid: gen dvp_lag11 = logdelegatedvp[_n-11] if _n > 11
by voterid: gen pvp_lag11 = logpersonalvp[_n-11] if _n > 11
replace lag_logdvp_nooverlap = dvp_lag11 if missing(lag_logdvp_nooverlap) & (end_lag11 < startdate) & !missing(end_lag11)
replace lag_logpvp_nooverlap = pvp_lag11 if missing(lag_logpvp_nooverlap) & (end_lag11 < startdate) & !missing(end_lag11)
drop end_lag11 dvp_lag11 pvp_lag11

by voterid: gen double end_lag12 = enddate[_n-12] if _n > 12
by voterid: gen dvp_lag12 = logdelegatedvp[_n-12] if _n > 12
by voterid: gen pvp_lag12 = logpersonalvp[_n-12] if _n > 12
replace lag_logdvp_nooverlap = dvp_lag12 if missing(lag_logdvp_nooverlap) & (end_lag12 < startdate) & !missing(end_lag12)
replace lag_logpvp_nooverlap = pvp_lag12 if missing(lag_logpvp_nooverlap) & (end_lag12 < startdate) & !missing(end_lag12)
drop end_lag12 dvp_lag12 pvp_lag12

by voterid: gen double end_lag13 = enddate[_n-13] if _n > 13
by voterid: gen dvp_lag13 = logdelegatedvp[_n-13] if _n > 13
by voterid: gen pvp_lag13 = logpersonalvp[_n-13] if _n > 13
replace lag_logdvp_nooverlap = dvp_lag13 if missing(lag_logdvp_nooverlap) & (end_lag13 < startdate) & !missing(end_lag13)
replace lag_logpvp_nooverlap = pvp_lag13 if missing(lag_logpvp_nooverlap) & (end_lag13 < startdate) & !missing(end_lag13)
drop end_lag13 dvp_lag13 pvp_lag13

by voterid: gen double end_lag14 = enddate[_n-14] if _n > 14
by voterid: gen dvp_lag14 = logdelegatedvp[_n-14] if _n > 14
by voterid: gen pvp_lag14 = logpersonalvp[_n-14] if _n > 14
replace lag_logdvp_nooverlap = dvp_lag14 if missing(lag_logdvp_nooverlap) & (end_lag14 < startdate) & !missing(end_lag14)
replace lag_logpvp_nooverlap = pvp_lag14 if missing(lag_logpvp_nooverlap) & (end_lag14 < startdate) & !missing(end_lag14)
drop end_lag14 dvp_lag14 pvp_lag14

by voterid: gen double end_lag15 = enddate[_n-15] if _n > 15
by voterid: gen dvp_lag15 = logdelegatedvp[_n-15] if _n > 15
by voterid: gen pvp_lag15 = logpersonalvp[_n-15] if _n > 15
replace lag_logdvp_nooverlap = dvp_lag15 if missing(lag_logdvp_nooverlap) & (end_lag15 < startdate) & !missing(end_lag15)
replace lag_logpvp_nooverlap = pvp_lag15 if missing(lag_logpvp_nooverlap) & (end_lag15 < startdate) & !missing(end_lag15)
drop end_lag15 dvp_lag15 pvp_lag15

by voterid: gen double end_lag16 = enddate[_n-16] if _n > 16
by voterid: gen dvp_lag16 = logdelegatedvp[_n-16] if _n > 16
by voterid: gen pvp_lag16 = logpersonalvp[_n-16] if _n > 16
replace lag_logdvp_nooverlap = dvp_lag16 if missing(lag_logdvp_nooverlap) & (end_lag16 < startdate) & !missing(end_lag16)
replace lag_logpvp_nooverlap = pvp_lag16 if missing(lag_logpvp_nooverlap) & (end_lag16 < startdate) & !missing(end_lag16)
drop end_lag16 dvp_lag16 pvp_lag16

by voterid: gen double end_lag17 = enddate[_n-17] if _n > 17
by voterid: gen dvp_lag17 = logdelegatedvp[_n-17] if _n > 17
by voterid: gen pvp_lag17 = logpersonalvp[_n-17] if _n > 17
replace lag_logdvp_nooverlap = dvp_lag17 if missing(lag_logdvp_nooverlap) & (end_lag17 < startdate) & !missing(end_lag17)
replace lag_logpvp_nooverlap = pvp_lag17 if missing(lag_logpvp_nooverlap) & (end_lag17 < startdate) & !missing(end_lag17)
drop end_lag17 dvp_lag17 pvp_lag17

by voterid: gen double end_lag18 = enddate[_n-18] if _n > 18
by voterid: gen dvp_lag18 = logdelegatedvp[_n-18] if _n > 18
by voterid: gen pvp_lag18 = logpersonalvp[_n-18] if _n > 18
replace lag_logdvp_nooverlap = dvp_lag18 if missing(lag_logdvp_nooverlap) & (end_lag18 < startdate) & !missing(end_lag18)
replace lag_logpvp_nooverlap = pvp_lag18 if missing(lag_logpvp_nooverlap) & (end_lag18 < startdate) & !missing(end_lag18)
drop end_lag18 dvp_lag18 pvp_lag18

by voterid: gen double end_lag19 = enddate[_n-19] if _n > 19
by voterid: gen dvp_lag19 = logdelegatedvp[_n-19] if _n > 19
by voterid: gen pvp_lag19 = logpersonalvp[_n-19] if _n > 19
replace lag_logdvp_nooverlap = dvp_lag19 if missing(lag_logdvp_nooverlap) & (end_lag19 < startdate) & !missing(end_lag19)
replace lag_logpvp_nooverlap = pvp_lag19 if missing(lag_logpvp_nooverlap) & (end_lag19 < startdate) & !missing(end_lag19)
drop end_lag19 dvp_lag19 pvp_lag19

by voterid: gen double end_lag20 = enddate[_n-20] if _n > 20
by voterid: gen dvp_lag20 = logdelegatedvp[_n-20] if _n > 20
by voterid: gen pvp_lag20 = logpersonalvp[_n-20] if _n > 20
replace lag_logdvp_nooverlap = dvp_lag20 if missing(lag_logdvp_nooverlap) & (end_lag20 < startdate) & !missing(end_lag20)
replace lag_logpvp_nooverlap = pvp_lag20 if missing(lag_logpvp_nooverlap) & (end_lag20 < startdate) & !missing(end_lag20)
drop end_lag20 dvp_lag20 pvp_lag20

**# Table 6 — Lagged delegated voting power in non-overlapping proposals
// Column 1: full model on the lag-eligible subsample (no lag terms)
// Column 2: same subsample, adding the lagged VP terms
eststo clear

eststo lagbase: reghdfe sameasleading ///
    logdelegatedvp logpersonalvp c.relativetime_hour ///
    logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1 & !missing(lag_logdvp_nooverlap), ///
    absorb(propid voterid) vce(robust) nocon

eststo lag1: reghdfe sameasleading ///
    logdelegatedvp logpersonalvp ///
    lag_logdvp_nooverlap lag_logpvp_nooverlap ///
    c.relativetime_hour logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1 & !missing(lag_logdvp_nooverlap), ///
    absorb(propid voterid) vce(robust) nocon

esttab lagbase lag1 using "output/tables/Table6_lagged_vp.rtf", ///
    starlevel(* 0.1 ** 0.05 *** 0.01) ///
    cells(b(star fmt(4)) se(par fmt(4))) ///
    legend label varlabels(_cons Constant) ///
    mtitles("Full Model" "+Lagged VP") ///
    pr2 r2 replace

**# Table 7 — Changes in delegated voting power and support for leading outcome
// Column 1: continuous change in log VP since the last non-overlapping proposal
// Column 2: change split into positive and negative components
// Column 3: direction dummies (delegation gained vs lost)
gen delta_logdvp = logdelegatedvp - lag_logdvp_nooverlap
gen delta_logpvp = logpersonalvp - lag_logpvp_nooverlap

gen delta_logdvp_pos = max(delta_logdvp, 0) if !missing(delta_logdvp)
gen delta_logdvp_neg = min(delta_logdvp, 0) if !missing(delta_logdvp)

gen dvp_increased = (delta_logdvp > 0) if !missing(delta_logdvp)
gen dvp_decreased = (delta_logdvp < 0) if !missing(delta_logdvp)

eststo clear

eststo delt1: reghdfe sameasleading ///
    delta_logdvp delta_logpvp ///
    c.relativetime_hour logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1 & !missing(delta_logdvp), ///
    absorb(propid voterid) vce(robust) nocon

eststo delt2: reghdfe sameasleading ///
    delta_logdvp_pos delta_logdvp_neg ///
    c.relativetime_hour logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1 & !missing(delta_logdvp), ///
    absorb(propid voterid) vce(robust) nocon

eststo delt3: reghdfe sameasleading ///
    dvp_increased dvp_decreased ///
    c.relativetime_hour logvoterhistory thresholdmet logmanavalue logabsdiff ///
    if bindingaction == 1 & !missing(delta_logdvp), ///
    absorb(propid voterid) vce(robust) nocon

esttab delt1 delt2 delt3 using "output/tables/Table7_delegation_change.rtf", ///
    starlevel(* 0.1 ** 0.05 *** 0.01) ///
    cells(b(star fmt(4)) se(par fmt(4))) ///
    legend label varlabels(_cons Constant) ///
    mtitles("Continuous Change" "Asymmetric Change" "Direction Dummies") ///
    pr2 r2 replace

di "All tables written to output/tables/."
