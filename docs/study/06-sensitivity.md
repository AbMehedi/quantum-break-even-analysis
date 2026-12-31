---
description: Which inputs control the P450 result, how Sobol indices work, and how the ranking depends on the chosen ranges.
---

# 6. What drives the answer

Six inputs go into the P450 result, and all are uncertain. Which one deserves the most attention?

## The method in plain words

Vary all inputs at once across their ranges and record how much the result moves. Then ask how much of that movement involves each input. That share is the **total Sobol index**. An index of 0.67 means the input is involved in about two thirds of all the variation.

| Input | Range |
| --- | --- |
| Power per qubit | 1 mW to 12 W |
| Qubit error rate | 0.1%, 0.01% or 0.001% |
| Quantum algorithm | THC or BLISS-THC |
| Classical core-hours | 4,570 to 71,138 |
| Quantum runs | 1 to 5 |
| Watts per core | 3.7 to 7.7 W |

The quantity studied is the energy ratio \(E_Q / E_C\) on a log scale. The report uses the SALib library with 4,096 base samples.

## The result

![Total Sobol indices for six inputs, for a wide and a narrow range of power per qubit](../images/study/sensitivity-light.svg#only-light)
![Total Sobol indices for six inputs, for a wide and a narrow range of power per qubit](../images/study/sensitivity-dark.svg#only-dark)

The blue bars are the report's result. **Power per qubit has an index of 0.67, more than all other inputs together.** The error rate follows with 0.16. Watts per core is below 0.01, so our stand-in value for older servers has little effect on the ranking.

The orange bars are an extra check, explained below.

## Check it by hand

You do not need the software to understand these numbers. On a log scale the energy ratio is a simple sum, so each input adds its own share of variance:

$$
\log\frac{E_Q}{E_C} = \log p + \log(N t) + \log n - \log H - \log w
$$

An input spread evenly between a low and a high value on a log scale has the variance

$$
V = \frac{\left[\log_{10}(\text{high}/\text{low})\right]^2}{12}
$$

!!! example "Extra check: reproducing the index"
    Power per qubit runs from 1 mW to 12 W, a factor of 12,000. So \(V = 4.08^2 / 12 = 1.39\).

    The total variance of all inputs is 2.07. The share is \(1.39 / 2.07 = 0.67\), the same as the report.

    Watts per core runs over a factor of only 2.1. So \(V = 0.318^2/12 = 0.008\), a share of 0.004.

The lesson is that **an index measures the width of the range you chose**, not only the physics. Double or halve any single input and the energy ratio moves by the same factor of two, whichever input it is.

## How sensitive is the ranking to assumptions?

Power per qubit ranks first because published estimates are so far apart. What if that gap closed?

!!! example "Extra check: a narrower power range"
    Suppose the 6–12 W estimates turn out to be irrelevant, and power is known to lie between 1 and 30 mW. The index for power per qubit falls from 0.67 to 0.21. The **qubit error rate** takes first place with 0.39, followed by power and algorithm.

So the finding "hardware power matters most" really says that **power is what we know least about today**.

## What each input does

A quicker way to use the results: change one thing and see what happens to the target.

| Change | Effect on the break-even power |
| --- | --- |
| Classical method needs half the core-hours | Halved |
| Two quantum runs instead of one | Halved |
| BLISS-THC replaced by DFTHC+SA | Raised about 4 times (P450) or 5 times (FeMoco) |
| Error rate from 0.1% to 0.01% | Raised about 7 times |
| THC replaced by BLISS-THC | Raised about 7 times (P450) or 12 times (FeMoco) |

The last row is an extra check.

## What can people control?

| Factor | Who controls it | Outlook |
| --- | --- | --- |
| Quantum algorithm | Theorists | Improving steadily, without new hardware |
| Classical method | Chemists and programmers | Improving too, which makes the target stricter |
| Number of runs | Depends on the quality of the starting state | Partly controllable |
| Grid location | Whoever runs the computer | Can be chosen today |
| Error rate | Hardware teams | A technology limit |
| Power per qubit | Hardware and cooling engineers | A technology limit, and the largest unknown |

## What was not varied

The report's ranking covers P450 only. The cycle time, the number of factories, the starting-state energy and manufacturing were held fixed or left out. [Chapter 9](09-critical-evaluation.md) shows that the number of factories matters.

## Check yourself

??? question "Watts per core has an index below 0.01. Is it unimportant?"
    Only for the ranking. Its range is narrow next to a factor of 12,000. It still moves each break-even range by up to 2.1 times, which can decide a close comparison.

??? question "Why use a log scale?"
    The inputs multiply together and span several powers of ten. Logs turn the product into a sum, so one very large input does not hide the rest.
