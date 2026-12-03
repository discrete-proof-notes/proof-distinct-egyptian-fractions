# Distinct Egyptian fractions preserve the full common denominator at fixed length

[Original question / 原题](https://oeis.org/A181700)

**Theorem.** Suppose n≥4 and 1=∑ 1/d_i is a representation by n positive unit fractions, with repetitions allowed. There is a representation by exactly n distinct unit fractions whose least common denominator is a multiple of lcm(d₁,…,d_n).

In particular the lcm of *all* denominators occurring at length n is the same with and without repetitions. This answers Max Alekseyev's 2022 question comparing OEIS A181700 and A357765. At n=3 the two values are 6 and 12. The statement about the lcm within each individual representation is stronger. [Original question](https://oeis.org/A181700) · [Unrestricted sequence](https://oeis.org/A357765)

Takenouchi already used fixed-length removal of repetitions to study the largest denominator in 1921, §III. His replacement of a pair with even denominator 2t by t+1 and t(t+1) can lose a factor of two. Preservation of a prescribed odd divisor is also explicit in Lemma 6.1 of OpenAI's *Short Egyptian fractions*. We use these earlier ideas and control the obstructing powers of two explicitly. Write v₂(d) for the exponent of two in d and call d non-dyadic if it has an odd factor greater than one. [Takenouchi, §III](https://www.jstage.jst.go.jp/article/ppmsj1919/3/6/3_6_78/_pdf/-char/en#page=3) · [Earlier odd-divisor lemma, section 6](https://github.com/openai/math/blob/main/preprints/Short-Egyptian-fractions-September-25-2026/Short-Egyptian-fractions-September-25-2026.pdf)

Let b=max v₂(d_i) in the original representation. In every step below, the odd part of the running lcm remains a multiple of its previous value. It will therefore suffice to preserve the original power 2^b.

**Preparing a distinguished denominator.** Suppose there is a non-dyadic denominator, but none of the non-dyadic denominators attains exponent b. Repeatedly merge a pair of equal pure powers of two into one term with half their denominator. Let j be the number of merges until all remaining pure powers of two are distinct. A descendant of the original denominator 2^b survives, with exponent at least b−j. The largest remaining pure exponent E is consequently at least b−j and is positive: a denominator 1 cannot occur alongside the non-dyadic terms. There must be a non-dyadic denominator with exponent at least E. Otherwise the single term 1/2^E has uniquely largest denominator exponent, which is impossible in a sum equal to 1, as multiplying by the lcm shows modulo two.

For a non-dyadic denominator d=t h, with t a power of two and h≥3 odd, use

    1/(t h) = 1/[t(h+1)] + 1/[t h(h+1)].

The larger new denominator contains the odd part h, is non-dyadic, and has exponent at least v₂(d)+1. After the j merges, the non-dyadic denominator just chosen has exponent e≥E≥b−j. Hence max(0,b−e)≤j, so at most j such splits recover exponent b or higher while keeping the length at most n. If a non-dyadic denominator already attained b in the original representation, take it as distinguished immediately. This includes the case b=0.

**Removing repetitions with the distinguished denominator present.** Use the following replacements on any duplicate pair d,d.

* For odd d, replace the pair by denominators (d+1)/2 and d(d+1)/2. An odd duplicate has d≥3. The second denominator is a multiple of d, so it can inherit any distinction.
* For even d different from the distinguished value, merge into one denominator d/2. This preserves the odd part of d.
* For a duplicate of the distinguished even value d=2^e h, h≥3 odd, put t=2^(e−1) and replace the pair by t(h+1), t h(h+1). Their reciprocal sum is 2/d; the second has exponent at least e and still contains h. Designate that denominator.

Each replacement leaves the length unchanged or decreases it. It strictly increases the sum of the squares of all unit fractions: merging two equal terms increases it, and replacing two equal terms by two unequal terms of the same sum increases it as well. Only finitely many representations of 1 of length at most n exist. Indeed, for a positive remainder R with at most k terms left, the smallest remaining denominator is at most k/R; apply this bound recursively after sorting. Thus the procedure ends with distinct terms, length at most n, the entire original odd part of the lcm, and a denominator divisible by 2^b.

**If all original denominators are powers of two**, merging duplicates eventually reaches the one-term representation 1: any nontrivial list of distinct pure powers would again have a unique largest exponent. Following an original largest denominator to 1 through at most n−1 merges gives b≤n−1. At length four the distinct denominators 2,3,8,24 sum reciprocally to 1, and the largest has exponent 3 and is non-dyadic. Repeatedly applying the displayed split to the largest denominator increases its exponent by at least one while appending one term. Both new denominators exceed the former largest and are distinct. This gives a distinct length-n representation with a denominator divisible by 2^(n−1), as required.

Finally, if the repetition-removal procedure produced fewer than n distinct terms, split the largest denominator D into D+1 and D(D+1) until length n is attained. The distinguished non-dyadic denominator survives, so the representation cannot be the singleton (1). Thus D>1, both new denominators are larger than D, and the latter is a multiple of D. This preserves divisibility of the lcm and finishes the proof. The identity at length three fails because 1/2+1/4+1/4 has lcm 4, whereas the unique distinct representation has denominators 2,3,6.

The companion program independently enumerates every nondecreasing representation of lengths 3 through 6. The counts are 3,14,147,3462. For each original lcm it directly tests whether any distinct representation has lcm divisible by it. These calculations are separate checks; the proof above covers all n. AI-assisted proof for independent review.


## Reproduce

- `python batch2-egyptian-check.py`
