# Exact counts for the interval theorem

[Entry](../README.md) · [Proof](Note.pdf) · [Text](Note.md) · [Search](layers.cs) · [Runner](layers.ps1)

## Enumeration by largest prime factor

The variable $w$ is the actual diameter. Section 10 gives the definitions of the columns. Each line below counts a single width. The final column counts the direct product and quotient comparisons. No strict product surplus occurred.

Run the following from the entry directory using PowerShell 7.5 or later. The program writes a file named for the selected range in the current directory. Choose a directory with no existing output of the same name. To run just one width, pass that width to both options.

~~~powershell
pwsh -NoProfile -NonInteractive -File extension/layers.ps1 -From 1 -Through 100
~~~

| Width | Intervals | Tables | Nodes | Leaves | Tests |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 |
| 10 | 1 | 0 | 0 | 0 | 0 |
| 11 | 3 | 0 | 0 | 0 | 0 |
| 12 | 3 | 0 | 0 | 0 | 0 |
| 13 | 4 | 0 | 0 | 0 | 0 |
| 14 | 5 | 0 | 0 | 0 | 0 |
| 15 | 6 | 0 | 0 | 0 | 0 |
| 16 | 8 | 0 | 0 | 0 | 0 |
| 17 | 8 | 1 | 9 | 0 | 0 |
| 18 | 11 | 0 | 0 | 0 | 0 |
| 19 | 11 | 0 | 0 | 0 | 0 |
| 20 | 12 | 1 | 9 | 0 | 0 |
| 21 | 14 | 1 | 19 | 0 | 0 |
| 22 | 12 | 4 | 120 | 1 | 1 |
| 23 | 15 | 8 | 82 | 5 | 5 |
| 24 | 22 | 4 | 128 | 1 | 1 |
| 25 | 20 | 14 | 978 | 32 | 28 |
| 26 | 21 | 32 | 1,196 | 43 | 34 |
| 27 | 25 | 14 | 1,728 | 27 | 17 |
| 28 | 27 | 21 | 3,831 | 32 | 15 |
| 29 | 27 | 27 | 3,335 | 30 | 13 |
| 30 | 39 | 60 | 2,252 | 53 | 47 |
| 31 | 31 | 53 | 3,635 | 51 | 48 |
| 32 | 36 | 35 | 3,197 | 36 | 30 |
| 33 | 36 | 51 | 3,633 | 97 | 97 |
| 34 | 36 | 99 | 5,135 | 201 | 189 |
| 35 | 40 | 150 | 35,438 | 1,481 | 987 |
| 36 | 49 | 102 | 20,962 | 567 | 257 |
| 37 | 42 | 72 | 25,220 | 970 | 614 |
| 38 | 45 | 114 | 32,062 | 925 | 469 |
| 39 | 54 | 146 | 38,744 | 1,121 | 610 |
| 40 | 58 | 211 | 71,423 | 5,298 | 4,214 |
| 41 | 51 | 173 | 65,705 | 3,478 | 2,558 |
| 42 | 67 | 332 | 234,476 | 10,967 | 3,718 |
| 43 | 56 | 260 | 162,144 | 8,338 | 4,370 |
| 44 | 67 | 534 | 191,566 | 8,604 | 4,675 |
| 45 | 72 | 580 | 254,346 | 24,342 | 17,128 |
| 46 | 69 | 727 | 261,127 | 15,908 | 7,736 |
| 47 | 68 | 609 | 310,055 | 17,944 | 11,453 |
| 48 | 93 | 675 | 339,677 | 19,397 | 9,446 |
| 49 | 77 | 659 | 1,133,399 | 75,510 | 17,975 |
| 50 | 84 | 821 | 436,741 | 28,762 | 13,237 |
| 51 | 84 | 953 | 477,953 | 28,822 | 11,126 |
| 52 | 93 | 1,391 | 557,991 | 30,848 | 14,021 |
| 53 | 85 | 963 | 696,255 | 34,081 | 7,558 |
| 54 | 109 | 1,055 | 840,787 | 48,088 | 19,649 |
| 55 | 101 | 1,180 | 1,544,852 | 130,923 | 96,773 |
| 56 | 113 | 1,581 | 3,712,805 | 311,405 | 75,567 |
| 57 | 106 | 1,404 | 2,084,872 | 149,341 | 70,538 |
| 58 | 103 | 1,776 | 2,718,618 | 202,753 | 74,441 |
| 59 | 102 | 1,656 | 2,483,034 | 178,718 | 81,936 |
| 60 | 147 | 2,744 | 2,450,750 | 147,509 | 40,398 |
| 61 | 117 | 2,144 | 2,766,518 | 158,416 | 32,187 |
| 62 | 118 | 2,775 | 2,764,287 | 154,350 | 31,480 |
| 63 | 138 | 3,728 | 10,074,438 | 893,125 | 148,239 |
| 64 | 133 | 1,823 | 4,371,169 | 303,663 | 53,632 |
| 65 | 132 | 2,496 | 8,251,908 | 581,140 | 172,867 |
| 66 | 161 | 3,768 | 8,891,274 | 523,687 | 97,816 |
| 67 | 133 | 2,539 | 7,933,597 | 517,589 | 158,415 |
| 68 | 153 | 4,092 | 10,719,312 | 660,840 | 119,507 |
| 69 | 151 | 5,077 | 9,850,559 | 577,066 | 153,703 |
| 70 | 174 | 5,832 | 16,959,466 | 1,793,513 | 984,385 |
| 71 | 148 | 6,772 | 7,099,848 | 670,232 | 525,542 |
| 72 | 208 | 7,349 | 10,162,689 | 845,762 | 514,863 |
| 73 | 156 | 5,186 | 10,254,918 | 752,617 | 393,732 |
| 74 | 170 | 5,176 | 15,907,080 | 1,177,022 | 640,910 |
| 75 | 189 | 7,127 | 17,768,593 | 2,319,169 | 1,815,836 |
| 76 | 191 | 8,406 | 22,038,732 | 2,043,182 | 1,341,414 |
| 77 | 192 | 9,643 | 86,772,841 | 7,465,201 | 2,478,100 |
| 78 | 214 | 13,565 | 47,442,529 | 3,393,074 | 1,514,342 |
| 79 | 177 | 10,739 | 41,536,635 | 2,939,689 | 1,422,657 |
| 80 | 231 | 14,420 | 41,543,610 | 3,272,110 | 1,379,066 |
| 81 | 214 | 7,377 | 39,109,753 | 2,650,698 | 978,256 |
| 82 | 205 | 7,297 | 47,198,837 | 3,298,008 | 1,152,620 |
| 83 | 203 | 4,949 | 58,484,193 | 3,382,592 | 838,248 |
| 84 | 279 | 12,921 | 88,402,249 | 8,913,717 | 3,761,420 |
| 85 | 224 | 9,949 | 65,520,525 | 8,535,150 | 7,421,603 |
| 86 | 232 | 12,395 | 66,780,837 | 6,474,301 | 4,379,060 |
| 87 | 238 | 14,923 | 66,929,665 | 6,406,892 | 4,702,096 |
| 88 | 268 | 22,148 | 134,052,702 | 10,712,620 | 6,056,150 |
| 89 | 226 | 10,525 | 108,806,769 | 8,537,951 | 4,673,877 |
| 90 | 305 | 21,069 | 78,292,915 | 7,044,688 | 4,284,696 |
| 91 | 255 | 17,774 | 556,877,726 | 52,654,087 | 22,002,980 |
| 92 | 271 | 28,762 | 174,761,520 | 13,925,529 | 6,315,374 |
| 93 | 262 | 27,619 | 254,662,545 | 18,616,492 | 7,460,836 |
| 94 | 272 | 30,500 | 263,082,632 | 20,273,311 | 7,720,637 |
| 95 | 275 | 32,800 | 351,174,210 | 35,574,580 | 25,617,045 |
| 96 | 341 | 37,142 | 364,200,980 | 29,546,816 | 14,352,558 |
| 97 | 267 | 21,811 | 425,806,731 | 33,482,689 | 19,317,352 |
| 98 | 304 | 35,203 | 1,779,688,339 | 174,116,888 | 92,333,099 |
| 99 | 322 | 39,815 | 807,930,633 | 61,866,956 | 27,450,310 |
| 100 | 337 | 39,917 | 684,728,025 | 50,378,116 | 25,375,296 |

## A second enumeration at widths 70 through 72

This calculation uses the [interval algorithm](../appendix/interval/interval_diameter.cs) and the same endpoint and cardinality conditions as Section 7. It counts subsets with a different branching rule. Its conclusions on these three widths agree with those above. The counts beyond the endpoint column belong to different search trees.

The [additional paper](Note.md) proves that the complement of any nonempty extremal valuation layer of a minimal witness cannot have size four. The companion article already excludes sizes one through three. If only one to four members were divisible by a prime, the other members would form a nonempty layer of valuation zero. Consequently every prime dividing a member divides at least five members. In a pool restricted by earlier deletions, an extremal layer with at most four points outside it must intersect every prospective witness, since the witness has at least ten points. The same argument then forces all those outside points to be absent.

The [script](widths.ps1) changes precisely three thresholds of the supplied interval algorithm before compilation. It excludes primes with at most four multiples in the interval, removes complements of size at most four, and retains only the empty complement and complements of at least five in the branching step. No restriction on rank is imposed. The argument just given shows that all three changes preserve every minimal witness. The other pruning bounds are those in the sections on local deletion and branching in the companion article.

The leaf limit is 16. Larger pools are split before the terminal subset enumeration. In a terminal pool the forced products and ratios form two initial bit sets. Adding a point takes the union with its diagonal product and all products and ratios against selected points. If either universe has more than 512 values the program uses integer reference counts instead. In both cases it tests the strict inequality between the number of products and one plus twice the number of distinct ratios above one.

### Cumulative counts

The following counts are cumulative over widths beginning at 70. The endpoint inequalities alone give 174, 148 and 208 eligible intervals at the three successive widths. Eligible intervals pass the endpoint tests. Windows are the intervals left after the prime and cardinality filters. Nodes count invocations in the final subset enumeration.

| Width | Eligible | Windows | Branch states | Leaves | Subset nodes |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 70 | 174 | 81 | 3,753,761 | 734,638 | 38,065,242,641 |
| 71 | 322 | 125 | 9,994,188 | 1,909,671 | 99,424,044,206 |
| 72 | 530 | 220 | 16,751,203 | 3,059,931 | 163,504,986,725 |

The routine returns immediately upon encountering a witness, before printing the completed row for that width. Each displayed row was completed with no witness. These three rows cover only the stated interval.

Run the following command in a fresh PowerShell 7.5 or later process from the entry directory. Use a working directory with no existing output file of the same name. The calculation can take substantial time. The row counts are deterministic. Timing is excluded from the comparison.

~~~powershell
pwsh -NoProfile -NonInteractive -File extension/widths.ps1 -From 70 -Through 72
~~~

The program calls the same method for an individual width when both arguments equal that width. For a single-width run compare the differences between consecutive cumulative rows.
