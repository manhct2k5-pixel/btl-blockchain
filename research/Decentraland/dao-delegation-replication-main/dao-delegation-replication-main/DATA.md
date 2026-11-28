# Data Documentation

This file describes every dataset in the package: where the data come from, what each file contains, how the raw files become the analysis sample, and how to work with the analysis dataset. The paper it supports is "Vote Delegation and Conformity in DAO Governance" (Ahmed, *Communications of the Association for Information Systems*, forthcoming).

## 1. Sources and why the raw data are included

The voting and proposal records come from the Decentraland DAO Transparency dataset (https://governance.decentraland.org/transparency/), which publishes the DAO's complete on-chain governance activity. The files in `data/raw/` are a snapshot retrieved on April 30, 2023. The Transparency dataset is a living export: downloading it today returns three more years of votes and proposals and possibly a different schema, so the published results can only be reproduced from this frozen snapshot. That is why the raw files ship with the package rather than a download instruction.

All records are public. Voters appear as pseudonymous Ethereum wallet addresses, exactly as the DAO publishes them; the package adds no information beyond what is already on chain.

The MANA token price series comes from Yahoo Finance (ticker MANA-USD) and is included so the market-condition control reproduces exactly.

## 2. Raw files

### `data/raw/votes.csv` (53,533 rows, one per vote cast)

| Column | Contents |
|--------|----------|
| Member | Voter's wallet address (pseudonymous, persistent across votes) |
| Snapshot ID | Proposal identifier; the join key to `proposals.csv` |
| Created | Vote timestamp (UTC, ISO 8601) |
| Proposal Title | Title of the proposal voted on |
| Choice # | Numeric vote choice: 1 = Yes, 2 = No, higher values = other options on multi-option proposals |
| Choice | Text of the selected choice |
| Vote Weight | Voter's share of the proposal's total voting power |
| Total VP | Voter's total voting power at the time of the vote |
| MANA VP, Names VP, LAND VP, L1 Wearables VP | Voting power from each personally held asset class |
| Delegated VP | Voting power delegated to this voter by others, locked at proposal launch |
| Rental VP | Voting power from rented LAND (not used; personal VP in the paper is the sum of the four asset classes above) |

### `data/raw/proposals.csv` (1,689 rows, one per proposal)

| Column | Contents |
|--------|----------|
| Proposal ID | Proposal identifier on the governance platform |
| Snapshot ID | The join key matching `votes.csv` |
| Author | Proposing wallet address |
| Type | Proposal type: grant, poi, poll, ban_name, governance, linked_wearables, draft, catalyst |
| Title | Proposal title |
| Started, Ended | Voting window (UTC, ISO 8601) |
| Threshold | Yes-VP acceptance threshold for the proposal |
| Status | Outcome: enacted, passed, rejected, finished, or active (still open at retrieval) |
| Forum Topic | Discussion-thread identifier on the Decentraland forum |
| Total VP, MANA VP, LAND VP, NAMES VP, DELEGATED VP | Aggregate voting power cast on the proposal |
| Votes | Number of votes cast |

### `data/raw/MANA-USD.csv` (daily, May 2018 to April 2023)

Standard Yahoo Finance daily series (Date, Open, High, Low, Close, Adj Close, Volume). Only the closing price is used; it enters the models as log(Close + 1).

## 3. From raw files to the analysis sample

`code/02_build_dataset.do` performs the following steps, in order. Understanding this funnel is the key to understanding every sample size in the paper.

1. Merge votes to proposals on Snapshot ID and keep matched records.
2. Drop proposals whose status is "active", since their outcome was still undetermined at retrieval.
3. Keep Yes and No votes only (Choice # of 1 or 2); multi-option votes are dropped.
4. For every proposal and hour, accumulate the Yes-VP and No-VP cast so far. Each vote is then assigned the cumulative tally through the end of the *previous* hour, so the tally a voter is compared against never includes their own vote.
5. Define the leading outcome from that lagged tally (Yes leading, No leading) and the dependent variable SupportsLeadingOutcome as agreement between the vote and the leading outcome. Votes cast in a proposal's first hour are dropped because no leading outcome exists yet.
6. Keep binding proposal types only: grant, poi, ban_name, governance, linked_wearables, and catalyst. Polls and drafts are non-binding signals and are excluded.

The result is `data/processed/dcl_vote_level.dta`: 32,085 binding Yes/No votes cast by 3,379 voters on 1,022 proposals between May 24, 2021 and April 28, 2023. Two further reductions happen at estimation time rather than in the data build:

- The two-way fixed-effects estimator drops singleton groups (voters or proposals contributing one observation), leaving 30,765 observations in Tables 3, 4, and 5.
- Tables 6 and 7 need a lag from a proposal that closed before the focal proposal opened, which exists for 24,842 observations.

## 4. Analysis dataset codebook (`data/processed/dcl_vote_level.dta`)

Variables as they appear in the manuscript:

| Manuscript name | Dataset variable | Construction |
|-----------------|------------------|--------------|
| SupportsLeadingOutcome | `sameasleading` | 1 if the vote matches the leading outcome at voting time |
| DelegatedVP | `logdelegatedvp` | log(delegated VP + 1) |
| PersonalVP | `logpersonalvp` | log(MANA VP + Names VP + LAND VP + L1 Wearables VP + 1) |
| VotingDelay | `relativetime_hour` | Hours elapsed since voting opened, divided by window length; 0 = open, 1 = close |
| VoterExperience | `logvoterhistory` | log(number of the voter's prior votes + 1) |
| ThresholdMet | `thresholdmet` | 1 if cumulative Yes-VP had already reached the proposal's threshold |
| VoteMargin | `logabsdiff` | log(absolute VP gap between Yes and No tallies + 1) |
| ManaValue | `logmanavalue` | log(MANA closing price in USD + 1) |

Supporting variables:

| Variable | Contents |
|----------|----------|
| `voterid`, `propid` | Anonymized numeric voter and proposal identifiers |
| `leading` | The leading outcome itself: 1 = Yes leading, 0 = No leading |
| `yes`, `no` | The vote cast |
| `yeswithleadingyes`, `yeswithleadingno`, `nowithleadingno`, `nowithleadingyes` | The four outcome cells decomposed in Table 5 (vote cast x outcome leading) |
| `lagcumyesvp`, `lagcumnovp` | Cumulative Yes/No VP through the previous hour; the raw material for `leading`, `thresholdmet`, and `logabsdiff` |
| `delegatedvp`, `personalvp`, `totalvp` | Raw (unlogged) voting power levels |
| `hourtime`, `startdate`, `enddate` | Vote hour and the proposal's voting window, used to build the non-overlapping lag in `code/03_tables.do` |
| `bindingaction` | 1 for all rows (the non-binding types are already dropped); kept so model code reads like the manuscript |

## 5. Using the data effectively

- **To reproduce the paper**, run `run_all.do` and compare `output/tables/` against the published tables. Nothing needs configuring beyond the working directory.
- **To run a single table**, open `code/03_tables.do` and run its section alone; every section loads the dataset fresh and is self-contained once `02_build_dataset.do` has been run once.
- **To modify a model**, note two conventions: all VP variables enter as log(x + 1), and every specification absorbs voter and proposal fixed effects with robust standard errors via `reghdfe`.
- **Delegation is sparse by design.** Delegated VP is positive in 6,149 of 32,085 votes (19 percent). Within-voter variation in delegated VP identifies the delegation coefficients under voter fixed effects, so subsetting the data can quickly exhaust that variation.
- **The leading outcome is hour-lagged.** Any new variable built from the running tally should use `lagcumyesvp`/`lagcumnovp`, not the contemporaneous cumulative columns, or it will mechanically include the focal vote.
- **Order ties deterministically.** Voters sometimes cast several votes within the same hour. Every sort in this package adds `propid` as a tiebreaker (plus `set sortseed 12345`) so sequence-dependent variables reproduce exactly; follow the same pattern in any extension.
- **To extend the sample past April 2023**, download the current Transparency export and rerun the pipeline. Expect schema drift, and note that results will differ from the published ones because the DAO has kept voting; that is a new sample, not a failed replication.

## 6. Attribution

If you use these data or code, please cite the paper (full citation in `README.md`), the Decentraland DAO Transparency dataset as the underlying source of the governance records, and Yahoo Finance for the MANA price series.
