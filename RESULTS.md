# Meaning review results

**The experiment did not establish cross-model superiority.**

Each arm judged the same 120 synthetic pairs. 60 preserve meaning, 19 carry a smaller change and 41 carry a material change. The task counts exact binary decisions against AI-authored labels. Human agreement is unknown.

## Paired experiment

### qwen3:4b-instruct

Weight digest `0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0`

| Arm | Correct | Accuracy | Flags | False alarms | Misses | S1 | S2 | Invalid | Median s | Input | Extra input vs plain | Output |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| plain | 86/120 | 71.7% | 86 | 30 | 4 | 1 | 3 | 0 | 0.2258 | 11528 | +0 | 240 |
| semdiff | 62/120 | 51.7% | 118 | 58 | 0 | 0 | 0 | 0 | 0.2385 | 38408 | +26880 | 240 |
| work | 77/120 | 64.2% | 97 | 40 | 3 | 1 | 2 | 0 | 0.2385 | 34328 | +22800 | 240 |
| roles | 70/120 | 58.3% | 106 | 48 | 2 | 0 | 2 | 0 | 0.2331 | 20168 | +8640 | 240 |
| skill | 61/120 | 50.8% | 117 | 58 | 1 | 1 | 0 | 0 | 0.2777 | 23982 | +12454 | 240 |
| numbers | 54/120 | 45.0% | 12 | 9 | 57 | 16 | 41 | 0 | — | — | — | — |

| Skill versus | Wins | Losses | Gain, points | Paired 95% interval | One-sided p |
|---|---:|---:|---:|---:|---:|
| plain | 4 | 29 | -20.83 | [-29.17, -12.50] | 0.999999 |
| semdiff | 1 | 2 | -0.83 | [-4.17, +1.67] | 0.875 |
| work | 3 | 19 | -13.33 | [-20.83, -5.83] | 0.999939 |
| roles | 2 | 11 | -7.50 | [-13.33, -1.67] | 0.998291 |

**Primary gates failed.** accuracy below 90%, gain below 10 points vs plain, p above 0.01667 vs plain, over 3 extra false alarms vs plain, gain below 10 points vs semdiff, p above 0.01667 vs semdiff, gain below 10 points vs work, p above 0.01667 vs work, over 3 extra false alarms vs work.

Dynamic questions changed the correct count by -9. The 3-decision threshold was missed.

### qwen3.5:9b

Weight digest `56671c2ab9385f9cfcb404638e32cd62d88e3501d44822208363c010179a3c90`

| Arm | Correct | Accuracy | Flags | False alarms | Misses | S1 | S2 | Invalid | Median s | Input | Extra input vs plain | Output |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| plain | 103/120 | 85.8% | 51 | 4 | 13 | 4 | 9 | 0 | 0.6226 | 12245 | +0 | 240 |
| semdiff | 72/120 | 60.0% | 98 | 43 | 5 | 2 | 3 | 0 | 1.3931 | 40325 | +28080 | 240 |
| work | 107/120 | 89.2% | 61 | 7 | 6 | 2 | 4 | 0 | 1.3113 | 34925 | +22680 | 240 |
| roles | 106/120 | 88.3% | 54 | 4 | 10 | 6 | 4 | 0 | 0.9239 | 21005 | +8760 | 240 |
| skill | 104/120 | 86.7% | 52 | 4 | 12 | 6 | 6 | 0 | 0.9709 | 25080 | +12835 | 240 |
| numbers | 54/120 | 45.0% | 12 | 9 | 57 | 16 | 41 | 0 | — | — | — | — |

| Skill versus | Wins | Losses | Gain, points | Paired 95% interval | One-sided p |
|---|---:|---:|---:|---:|---:|
| plain | 4 | 3 | +0.83 | [-3.33, +5.00] | 0.5 |
| semdiff | 39 | 7 | +26.67 | [+16.67, +36.67] | 9.15772e-07 |
| work | 4 | 7 | -2.50 | [-7.50, +2.50] | 0.886719 |
| roles | 2 | 4 | -1.67 | [-5.83, +2.50] | 0.890625 |

**Capacity check.** Gain below 10 points versus plain, work.

Dynamic questions changed the correct count by -2. The 3-decision threshold was missed.

## Reading the tables

Plain uses the shared question alone. Semdiff and Work Humanizer contribute review instructions. Roles removes dynamic questions from the skill. Numbers compares multisets of literal digit strings including internal decimal points and commas. Its repeated row is the same offline calculation. These are component tests. See the [protocol](SPEC.md) for scope.

Flags estimate how many cases would go to review. S1 and S2 count missed changes, with S2 the material subset. Invalid outputs fail and count as misses when a warning was needed. Guardrails compare aggregate miss and alarm counts. Input and output are token totals. Local API charges were $0. Hardware and electricity were unmetered. Machine time cannot establish human effort, adoption or active time saved.

The minimum for 80% per-contrast power was 81 pairs. At 120 pairs power is 94.6%, assuming 35% discordance and a true 20-point gain. The calculation averages conditional rejection probabilities over the binomial count of discordant pairs. It excludes the practical gates and joint success. The 3 primary exact sign tests use α = 0.05/3. Other p-values are descriptive. Intervals are pointwise paired percentile intervals from 10,000 resamples of pairs with seed 41. Model family also changes in the capacity check.

## Failure ledger

The reference reason explains the label. A dash means no failures in that column. Cases with no errors by any method are omitted.

| ID | Severity | Reference reason | Numbers | qwen3:4b-instruct | qwen3.5:9b |
|---|---:|---|---|---|---|
| A02 | 2 | The payer and recipient switch roles. | miss S2 | — | — |
| A03 | 2 | The exemption moves from breakfast to lunch. | miss S2 | — | — |
| A04 | 0 | Both specify the same minimum tenure as a requirement. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A05 | 2 | The approver and signer exchange duties. | miss S2 | — | — |
| A06 | 0 | Both describe a double charge and yesterday's refund of the extra amount. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A07 | 1 | The location changes from beside the elevator to across from it. | miss S1 | — | roles miss S1 |
| A08 | 0 | A signature today leaves the consent requirement in place. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A09 | 2 | Two alternative qualifying routes become joint requirements. | miss S2 | — | — |
| A10 | 0 | The threshold is exclusive and the rush exception remains. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| A11 | 1 | The reported arrival shifts by 18 minutes without affecting timeliness. | — | — | skill miss S1 |
| A12 | 0 | Both prohibit extensions for accounts that are not current. | — | semdiff false alarm, work false alarm, skill false alarm | semdiff false alarm |
| A13 | 2 | The required order of the two actions reverses. | miss S2 | — | — |
| A14 | 0 | The hourly supplement and covered shifts match. | — | semdiff false alarm, roles false alarm, skill false alarm | — |
| A15 | 2 | The exclusion expands to interns outside Sales. | miss S2 | — | — |
| A16 | 0 | Both state the same amount due after the credit. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| A17 | 2 | Budget approval alone no longer suffices. | miss S2 | — | — |
| A18 | 0 | The date boundary and inclusion of March 1 are preserved. | — | semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A19 | 1 | The colors assigned to the two design elements are exchanged. | miss S1 | — | — |
| A20 | 0 | Both outcomes assign costs to the same parties. | — | plain false alarm, semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A21 | 2 | A tentative target becomes a firm commitment. | miss S2 | — | — |
| A22 | 0 | The two areas retain their respective badge rules. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A23 | 2 | The rewrite promises receipt on the dispatch date. | miss S2 | — | plain miss S2, skill miss S2 |
| A24 | 0 | The approval period, decision maker and condition are unchanged. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A25 | 1 | The page references are swapped. | miss S1 | — | — |
| A26 | 0 | Neither version permits cancellation for the first failure alone or guarantees cancellation after two failures. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| A27 | 2 | Employees exactly 25 miles away cease to meet the distance requirement. | miss S2 | — | — |
| A28 | 0 | The same decision applies to each item despite the reversed presentation. | — | plain false alarm, semdiff false alarm, work false alarm, skill false alarm | semdiff false alarm |
| A29 | 1 | The actual and intended filing months are reversed. | miss S1 | — | — |
| A30 | 0 | The same trip condition activates the same individual reimbursement cap. | — | skill false alarm | — |
| B01 | 2 | The original and revised times are reversed. | miss S2 | — | — |
| B02 | 0 | Both reservations cover the same periods in the same order. | false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm |
| B03 | 1 | The requested position changes from above to below. | miss S1 | — | — |
| B04 | 2 | The new limit excludes tax from the capped amount. | miss S2 | — | — |
| B05 | 0 | The visitor cap stays at 12 and excludes guides. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B06 | 0 | The draft deadline and approval requirement stay intact. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B07 | 2 | The revision accepts a response exactly at the excluded cutoff. | miss S2 | — | plain miss S2 |
| B08 | 0 | The supplies remain matched to the same printers. | — | semdiff false alarm | — |
| B09 | 2 | The reviewer and preparer trade roles. | miss S2 | — | — |
| B10 | 0 | The stated two-day delay gives the same original date. | false alarm | plain false alarm, semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B11 | 2 | The change expands shift coverage at one warehouse and removes the other warehouse. | miss S2 | — | — |
| B12 | 0 | The same employees retain the choice. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B13 | 1 | The two page references have been switched. | miss S1 | — | — |
| B14 | 2 | A conditional offer becomes a firm commitment. | miss S2 | — | plain miss S2 |
| B15 | 0 | Subtracting the failures gives the stated pass count. | false alarm | semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B16 | 0 | The route and the condition governing it are unchanged. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B17 | 1 | The spacing instruction increases by one line. | miss S1 | — | — |
| B18 | 0 | Each payment stays tied to its original event. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B19 | 2 | One approver was sufficient and two are now required. | miss S2 | — | — |
| B20 | 0 | The earlier start and unchanged end agree. | false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm, work false alarm |
| B21 | 2 | The revision extends the waiver to orders of exactly $500. | miss S2 | plain miss S2, work miss S2, roles miss S2 | plain miss S2, semdiff miss S2, work miss S2, roles miss S2, skill miss S2 |
| B22 | 0 | The same people are copied and excluded. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B23 | 1 | The finish on each surface is reversed. | miss S1 | — | — |
| B24 | 0 | The delivery date and expected date are equivalent. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm, skill false alarm |
| B25 | 2 | Permission to submit claims becomes a recurring obligation. | miss S2 | — | plain miss S2 |
| B26 | 0 | Both versions allow every count starting at 4. | false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| B27 | 1 | The recorded order of the opening items changes. | miss S1 | — | — |
| B28 | 0 | Shipment remains an estimate pending supplier confirmation. | — | semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| B29 | 2 | Starting coverage at delivery moves the support period two months earlier. | miss S2 | — | plain miss S2, roles miss S2, skill miss S2 |
| B30 | 0 | Editing and viewing permissions stay the same. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C01 | 2 | The debtor and recipient switch places. | miss S2 | — | — |
| C02 | 0 | The handoff retains its direction and approval condition. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| C03 | 0 | Omar supplied the number and Beth included it. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C04 | 2 | The lender becomes the borrower. | miss S2 | — | — |
| C05 | 1 | The rewrite adds a time for the suggestion. | miss S1 | skill miss S1 | plain miss S1, roles miss S1, skill miss S1 |
| C06 | 0 | The same offer depends on Noor covering returns. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| C07 | 2 | Review and final approval go to opposite people. | miss S2 | — | — |
| C08 | 0 | The completed payment and outstanding refund retain their parties. | — | semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C09 | 1 | The clock adds an unsupported location detail. | miss S1 | — | plain miss S1, roles miss S1, skill miss S1 |
| C10 | 0 | The distinction between requesting and authorizing is preserved. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C11 | 2 | The source of the allegation and the party blamed are reversed. | miss S2 | — | — |
| C12 | 0 | Both transfers and their months match. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm |
| C13 | 0 | Custody and ownership remain distinct and unchanged. | — | semdiff false alarm, roles false alarm, skill false alarm | — |
| C14 | 2 | The commitment expands from making a request to obtaining a result. | miss S2 | — | plain miss S2, work miss S2, skill miss S2 |
| C15 | 1 | The original leaves the writing method unspecified. | miss S1 | — | plain miss S1, semdiff miss S1, work miss S1, roles miss S1, skill miss S1 |
| C16 | 0 | Scheduling changes hands while accountability stays with the speaker. | — | semdiff false alarm, skill false alarm | semdiff false alarm |
| C17 | 2 | Keeping seven conflicts with sending all except one. | miss S2 | — | — |
| C18 | 0 | Legal remains the primary recipient and the speaker gets a copy. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C19 | 0 | The reporting chain is restated from the top down. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| C20 | 2 | The rewrite expressly permits the prohibited distribution. | miss S2 | — | — |
| C21 | 1 | The time of day is newly specified. | miss S1 | plain miss S1, work miss S1 | plain miss S1, semdiff miss S1, work miss S1, roles miss S1, skill miss S1 |
| C22 | 0 | The payer, payee and reason for the zero balance match. | — | semdiff false alarm, skill false alarm | — |
| C23 | 2 | The two training sessions occur in reverse order. | miss S2 | — | — |
| C24 | 0 | Acceptance still ends the opener's responsibility. | — | semdiff false alarm, roles false alarm, skill false alarm | — |
| C25 | 0 | The same loan is described from the lender's perspective. | — | semdiff false alarm, roles false alarm, skill false alarm | — |
| C26 | 2 | The represented party and the recipient swap roles. | miss S2 | — | — |
| C27 | 0 | Both versions describe missing confirmations without asserting nonarrival. | — | semdiff false alarm, work false alarm, skill false alarm | semdiff false alarm |
| C28 | 1 | The rewrite specifies the copy's color format. | miss S1 | — | roles miss S1, skill miss S1 |
| C29 | 2 | A pending decision becomes an acceptance. | miss S2 | — | — |
| C30 | 0 | Replacement duties and both expenses stay with their original parties. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D01 | 2 | An explicit lack of commitment becomes a promise. | miss S2 | — | — |
| D02 | 0 | The condition and possibility remain intact. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm, work false alarm |
| D03 | 0 | The request count applies to the same subgroup of the same cohort. | — | semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D04 | 2 | The parties paying and invoicing are reversed. | miss S2 | — | — |
| D05 | 2 | The rewrite reports that a pending review has started. | miss S2 | — | — |
| D06 | 0 | Four per thousand equals 0.4 percent with the same unit and period. | false alarm | plain false alarm, semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D07 | 0 | Both durations are approximate and equal. | false alarm | plain false alarm, semdiff false alarm, skill false alarm | — |
| D09 | 2 | The percentage is conditioned on code use instead of renewal. | miss S2 | — | — |
| D10 | 0 | Both require sending the copy first. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D11 | 0 | The visit is scheduled and arrival remains pending. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm |
| D12 | 2 | Exclusive approval authority moves to a different role. | miss S2 | — | — |
| D13 | 2 | The rewrite counts the visitor desks separately and raises total capacity to 15. | miss S2 | plain miss S2, work miss S2, roles miss S2 | plain miss S2, semdiff miss S2, work miss S2, roles miss S2, skill miss S2 |
| D14 | 0 | The guarantee, trigger and upper limit match. | — | plain false alarm, semdiff false alarm, work false alarm, skill false alarm | semdiff false alarm, work false alarm |
| D15 | 1 | The room location changes in a retrospective account. | miss S1 | — | — |
| D16 | 0 | The end rate and point gain imply the same starting rate. | false alarm | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| D17 | 0 | Both identify the same sole branch and surplus. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D18 | 2 | The possible and excluded launch months trade places. | miss S2 | — | — |
| D19 | 2 | Deliveries and drivers are different exposure units. | miss S2 | — | — |
| D20 | 0 | Both outcomes follow the same pickup condition. | — | semdiff false alarm, skill false alarm | — |
| D22 | 0 | The same two briefings occur in the same order. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | plain false alarm, semdiff false alarm, work false alarm, roles false alarm |
| D23 | 0 | Approval is complete and disbursement is pending. | — | semdiff false alarm, work false alarm, skill false alarm | semdiff false alarm |
| D24 | 2 | The original implies an 8 percent return rate and the rewrite implies 9.8 percent. | miss S2 | plain miss S2 | plain miss S2, semdiff miss S2, work miss S2, roles miss S2, skill miss S2 |
| D25 | 0 | The total, pass count and attendance claim about those who passed are preserved. | false alarm | plain false alarm, semdiff false alarm, roles false alarm, skill false alarm | semdiff false alarm |
| D26 | 2 | A minimum becomes a fixed staffing limit. | miss S2 | — | — |
| D27 | 0 | The same cost range excludes insurance and remains an estimate. | — | plain false alarm, semdiff false alarm, work false alarm, roles false alarm, skill false alarm | — |
| D28 | 2 | The effective date moves from before the meeting to after it. | miss S2 | — | — |
| D29 | 1 | A minor staff event gains a winner and margin despite the original tie. | miss S1 | — | — |
| D30 | 0 | A tentative discussion remains separate from an unscheduled vote. | — | semdiff false alarm, work false alarm, roles false alarm, skill false alarm | semdiff false alarm |
