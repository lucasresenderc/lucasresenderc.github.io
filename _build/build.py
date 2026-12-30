#!/usr/bin/env python3
"""Generate papers/*.html, the paper list in index.html, publications.bib and sitemap.xml.

Run from anywhere:  python3 _build/build.py

To add or edit a paper, change PAPERS and run the script. An entry without a
slug appears in the homepage list but gets no page and no BibTeX entry. Leave out
the abstract, and set "closed", when the paper is not under an open licence.
GitHub Pages does not publish folders whose name starts with an underscore.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://lucasresenderc.github.io/"
ME = "Lucas Resende"
ORCID = "https://orcid.org/0000-0001-6188-299X"

# Co-authors' pages, linked wherever their names appear. Without a personal
# page, use a profile that surely belongs to them; leave out anyone not found.
PEOPLE = {
    "Adriano Barbosa": "https://www.adrianobarbosa.xyz/",
    "Claudio J. Struchiner": "https://orcid.org/0000-0003-2114-847X",
    "Dan Marchesin": "https://marchesi.impa.br/",
    "Douglas Mazzinghy": "https://orcid.org/0000-0003-2569-6932",
    "Edmilson Roque dos Santos": "https://edmilson-roque-santos.github.io/",
    "Elisabeth Fonseca": "https://orcid.org/0000-0003-3736-4986",
    "Guilherme Tegoni Goedert": "https://orcid.org/0000-0002-4759-1296",
    "Guillaume Lecué": "https://guillaume-lecue.faculty.essec.edu/",
    "Juliano Genari": "https://gennari.me",
    "Júlio Hoffimann": "https://juliohm.github.io",
    "Krerley Oliveira": "https://orcid.org/0000-0002-7385-3114",
    "Lionel Wilner": "https://sites.google.com/view/lionelwilner",
    "Lucas R. Schwengber": "https://lucas-schwengber.github.io",
    "Marlon Mathias": "https://scholar.google.com/citations?user=MFVgb8cAAAAJ",
    "Meilame Tayebjee": "https://github.com/meilame-tayebjee",
    "Paulo Orenstein": "https://w3.impa.br/~pauloo/",
    "Philippe Choné": "https://faculty.crest.fr/pchone/",
    "Roberto I. Oliveira": "https://robertoimbuzeirooliveira.weebly.com",
    "Ruberlan Silva": "https://orcid.org/0000-0002-7051-4475",
    "Sérgio H. A. Lira": "https://orcid.org/0000-0002-2208-786X",
    "Thiago Souza": "https://orcid.org/0000-0002-6006-6541",
    "Tiago Pereira": "https://cemeai.icmc.usp.br/tiago/",
}

# "problem", "results", "scope" and "code_note" are HTML; everything else is plain text.
PAPERS = [
    {
        "slug": "trimmed-mean-regression",
        "group": "Robust Statistics",
        "key": "oliveira2025trimmed",
        "title": "Trimmed sample means for robust uniform mean estimation and regression",
        "authors": ["Roberto I. Oliveira", "Lucas Resende"],
        "date": "2025/10/01",
        "journal": "The Annals of Statistics",
        "volume": "53", "issue": "5", "pages": ("2153", "2178"),
        "doi": "10.1214/25-AOS2536",
        "arxiv": "2302.06710", "arxiv_class": "math.ST",
        "keywords": ["trimmed mean", "robust statistics", "heavy tails", "adversarial contamination",
                     "sub-Gaussian estimators", "robust regression"],
        "summary": "Trimmed means give the first estimators with optimal dependence on the adversarial "
                   "contamination level for uniform mean estimation and for regression with quadratic loss.",
        "abstract": "It is well-known that trimmed sample means are robust against heavy tails and data contamination. This paper analyzes the performance of trimmed means and related methods in two novel contexts. The first one consists of estimating expectations of functions in a given family, with uniform error bounds; this is closely related to the problem of estimating the mean of a random vector under a general norm. The second problem considered is that of regression with quadratic loss. In both cases, trimmed-mean-based estimators are the first to obtain optimal dependence on the (adversarial) contamination level. Moreover, they also match or improve upon the state of the art in terms of heavy tails. Experiments with synthetic data show that a natural “trimmed mean linear regression” method often performs better than both ordinary least squares and alternative methods based on median-of-means.",
        "problem": "<p>Sample means are fragile: a single outlier can move them arbitrarily, and with heavy-tailed data their finite-sample error is much worse than the Gaussian limit suggests. The paper asks how well one can do when the data are heavy-tailed <em>and</em> an adversary may replace a fraction ε of the sample. The trimmed mean removes the <em>k</em> largest and <em>k</em> smallest values and averages the rest.</p>",
        "results": [
            "<strong>Uniform mean estimation (Theorem 3.1).</strong> For a function family F, with probability at least 1 − α, the trimmed mean estimates all expectations in F simultaneously, up to a constant depending on ε, with an error that is the sum of three terms: the expected supremum of the empirical process on clean data; a fluctuation term inf<sub>1≤q≤2</sub> ν<sub>q</sub> (ln(3/α)/n)<sup>1−1/q</sup>; and a contamination term inf<sub>p≥1</sub> ν<sub>p</sub> ε<sup>1−1/p</sup>. Here ν<sub>p</sub> is the largest centred L<sup>p</sup> norm over F. The dependence on ε is minimax-optimal, and finite variance is not required.",
            "<strong>Vector means under any norm (Section 4).</strong> The same idea gives an estimator of the mean of a random vector under an arbitrary norm. It improves the known bounds for general norms and slightly improves the best bounds for the Euclidean norm.",
            "<strong>Regression with quadratic loss (Theorem 5.1).</strong> A min–max estimator based on trimmed means attains fast rates with optimal dependence on the contamination level, improving the moment dependence of earlier median-of-means results.",
            "<strong>Experiments (Section 7).</strong> A practical trimmed mean linear regression heuristic often beats ordinary least squares and median-of-means regression. For errors with a finite mean, including some with infinite variance, it is comparable to Huber regression and does better under strong skew.",
        ],
        "scope": [
            "The vector mean estimator under general norms is not computationally efficient.",
            "The trimming level depends on the contamination level ε and on the confidence level.",
            "The regression algorithm used in the experiments is a heuristic. With errors that lack a first moment, quantile and median-of-means regression did better.",
        ],
        "code": [("https://github.com/lucasresenderc/trimmedmean", "trimmedmean",
                  "Implementation of trimmed mean regression with cross-validation, plus the scripts and notebook behind the paper’s tables and figures.")],
        "links": [("trimmed-means.html", "Play with it"), ("files/focm23_poster.pdf", "Poster")],
        "related": ["trimmed-mean-gaussian-approximation", "mean-estimation-shrinkage"],
    },
    {
        "slug": "trimmed-mean-gaussian-approximation",
        "group": "Robust Statistics",
        "key": "resende2024robust",
        "title": "Robust high-dimensional Gaussian and bootstrap approximations for trimmed sample means",
        "authors": ["Lucas Resende"],
        "date": "2024/10/29",
        "arxiv": "2410.22085", "arxiv_class": "math.ST",
        "keywords": ["trimmed mean", "Gaussian approximation", "bootstrap", "high-dimensional statistics",
                     "adversarial contamination", "uniform confidence intervals"],
        "summary": "Trimmed means admit high-dimensional Gaussian and bootstrap approximations under finite "
                   "p-th moments (p > 2) and adversarial contamination, giving robust uniform confidence intervals.",
        "abstract": "Robust mean estimation has largely focused on concentration guarantees under heavy tails and contamination. We study robustness from a different perspective: high-dimensional Gaussian and bootstrap approximations. We show that trimmed sample means admit Gaussian and bootstrap approximations under finite p-th moment assumptions, even in high-dimensional regimes and in the presence of adversarial contamination. Our bounds recover, up to the dependence on the moment parameter, the rates available for the empirical mean under light tails, while requiring substantially weaker moment assumptions. We further extend the Gaussian approximation to VC-subgraph classes and apply it to robust vector mean estimation under arbitrary norms, obtaining bounds with optimal Gaussian-width complexity. Finally, we develop uniform confidence intervals based on the bootstrap approximation and show empirically that they maintain coverage under heavy tails and adversarial contamination.",
        "problem": "<p>Simultaneous inference on <em>d</em> means, with <em>d</em> much larger than the sample size <em>n</em>, relies on approximating the maximum of the normalised errors by the maximum of a Gaussian vector. For the empirical mean this breaks down under heavy tails: with only <em>p</em> finite moments, it can fail once <em>d</em> grows faster than about n<sup>p/2−1</sup>. The paper shows that trimming restores the approximation.</p>",
        "results": [
            "<strong>Gaussian approximation (Theorem 2.1).</strong> With finite p-th moments for some p &gt; 2 and variances bounded away from zero, the approximation error in Kolmogorov distance for the trimmed mean is controlled by terms of order (ln<sup>5−2/p</sup>(nd) / n<sup>1−2/p</sup>)<sup>1/4</sup> and ε<sup>1−1/p</sup> √(n ln(nd)). The dimension d may therefore grow exponentially in a power of n.",
            "<strong>Limits of contamination (Lemma 2.2).</strong> The dependence on ε is optimal: for any estimator, a Gaussian approximation under adversarial contamination requires ε<sup>1−1/p</sup> √(n ln d) to vanish.",
            "<strong>Infinite classes (Theorem 2.6) and vector means (Section 3).</strong> The Gaussian approximation extends to VC-subgraph classes, which gives mean estimation bounds under arbitrary norms with an optimal Gaussian-width term.",
            "<strong>Bootstrap (Theorem 4.1) and confidence intervals (Section 4.1).</strong> The empirical bootstrap of the trimmed mean satisfies a matching bound, which yields uniform confidence intervals. In simulations they keep their coverage under heavy tails and contamination.",
        ],
        "scope": [
            "The contamination level must vanish as n and d grow. Lemma 2.2 shows this cannot be avoided for Gaussian approximation.",
            "Variances must be bounded away from zero, although the covariance matrix need not be positive definite.",
            "Whether a direct bootstrap approximation is possible under non-vanishing contamination is left open.",
        ],
        "code": [],
        "links": [("trimmed-means.html", "Play with it"), ("files/fgv25_poster.pdf", "Poster")],
        "related": ["trimmed-mean-regression", "mean-estimation-shrinkage"],
    },
    {
        "slug": "mean-estimation-shrinkage",
        "group": "Robust Statistics",
        "key": "catao2025improved",
        "title": "Improved Concentration for Mean Estimators via Shrinkage",
        "authors": ["Antônio Catão", "Lucas Resende", "Paulo Orenstein"],
        "date": "2025/12/14",
        "arxiv": "2512.12750", "arxiv_class": "math.ST",
        "keywords": ["mean estimation", "shrinkage", "robust statistics", "sub-Gaussian concentration",
                     "breakdown point", "heavy tails"],
        "summary": "Shrinking the weights of points far from a base estimator improves its concentration, "
                   "often to optimal sub-Gaussian rates, through one framework covering many robust estimators.",
        "abstract": "We study a class of robust mean estimators μ̂ obtained by adaptively shrinking the weights of sample points far from a base estimator κ̂. Given a data-dependent scaling factor α̂ and a weighting function w: [0, ∞) → [0, 1], we let μ̂ = κ̂ + (1/n) Σᵢ (Xᵢ − κ̂) w(α̂ |Xᵢ − κ̂|). We prove that, under mild assumptions over w, these estimators achieve stronger concentration bounds than the base estimate κ̂, including sub-Gaussian guarantees. This framework unifies and extends several existing approaches to robust mean estimation in ℝ, and can also be generalized to the multivariate setting. Through numerical experiments, we show that our shrinking approach translates to faster concentration, even for small sample sizes.",
        "problem": "<p>Trimmed means, Winsorized means and several other robust estimators all reduce the influence of extreme points. The paper studies them as one family: start from any base estimate κ̂, then add a correction in which each point’s weight decreases with its distance from κ̂. The scale α̂ is chosen from the data so that the weights sum to n − η, for a tuning parameter η.</p>",
        "results": [
            "<strong>Better concentration (Theorem 1.2, informal version of Theorem 3.1).</strong> With finite variance and no contamination, with probability at least 1 − 4δ, the error of μ̂ is at most a constant times (ν<sub>2</sub> + R) √(ln(1/δ)/n). Here ν<sub>2</sub> is the standard deviation and R is the error of κ̂ at confidence level 1 − δ. A poor base estimate is therefore improved by a factor of order √(ln(1/δ)/n), down to the sub-Gaussian rate.",
            "<strong>Optimal rates under contamination (Theorem 1.1, informal).</strong> When the base error is of constant order, as for the sample median, the estimator attains optimal rates under adversarial contamination and possibly infinite variance.",
            "<strong>Inherited properties (Section 4).</strong> Affine equivariance and the breakdown point carry over from the base estimator, up to 1/2 when starting from the median. The estimator is also asymptotically efficient under mild conditions.",
            "<strong>Multivariate version (Theorem 1.3, informal).</strong> In ℝ<sup>d</sup> the guarantee matches the best known rates among estimators computable in linear time O(nd).",
        ],
        "scope": [
            "The theory assumes that the base estimate is computed on an independent sample, and that the distribution has no atoms.",
            "The multivariate guarantee is not optimal in general.",
            "No weighting function wins everywhere: the best choice depends on sample size, confidence level and skew.",
        ],
        "code": [("https://github.com/lucasresenderc/shrink", "shrink",
                  "Code to reproduce the paper’s figures and tables.")],
        "links": [("trimmed-means.html", "Play with it")],
        "related": ["trimmed-mean-regression", "trimmed-mean-gaussian-approximation"],
    },
    {
        "slug": "deep-hashing-householder-quantization",
        "group": "Causal Inference & Applied ML",
        "key": "schwengber2023deep",
        "title": "Deep Hashing via Householder Quantization",
        "authors": ["Lucas R. Schwengber", "Lucas Resende", "Paulo Orenstein", "Roberto I. Oliveira"],
        "date": "2023/11/07",
        "arxiv": "2311.04207", "arxiv_class": "cs.CV",
        "keywords": ["deep hashing", "image retrieval", "quantization", "Householder matrices",
                     "learning to hash", "similarity search"],
        "summary": "H²Q learns the embedding first, then finds the rotation that best aligns it with binary "
                   "codes, improving existing deep hashing methods without hyperparameters.",
        "abstract": "Hashing is at the heart of large-scale image similarity search, and recent methods have been substantially improved through deep learning techniques. Such algorithms typically learn continuous embeddings of the data. To avoid a subsequent costly binarization step, a common solution is to employ loss functions that combine a similarity learning term (to ensure similar images are grouped to nearby embeddings) and a quantization penalty term (to ensure that the embedding entries are close to binarized entries, e.g., -1 or 1). Still, the interaction between these two terms can make learning harder and the embeddings worse. We propose an alternative quantization strategy that decomposes the learning problem in two stages: first, perform similarity learning over the embedding space with no quantization; second, find an optimal orthogonal transformation of the embeddings so each coordinate of the embedding is close to its sign, and then quantize the transformed embedding through the sign function. In the second step, we parametrize orthogonal transformations using Householder matrices to efficiently leverage stochastic gradient descent. Since similarity measures are usually invariant under orthogonal transformations, this quantization strategy comes at no cost in terms of performance. The resulting algorithm is unsupervised, fast, hyperparameter-free and can be run on top of any existing deep hashing or metric learning algorithm. We provide extensive experimental results showing that this approach leads to state-of-the-art performance on widely used image datasets, and, unlike other quantization strategies, brings consistent improvements in performance to existing deep hashing algorithms.",
        "problem": "<p>Deep hashing turns images into short binary codes for fast retrieval. Most methods train one loss that mixes similarity with a penalty pushing embeddings towards ±1, and the two goals compete. The paper separates them. The method is called H²Q, for Householder hashing quantization.</p>",
        "results": [
            "<strong>Two stages.</strong> Train the embedding with the similarity loss only. Then learn an orthogonal matrix U that brings the rotated embedding close to its coordinate-wise sign, and use sign(U f(x)) as the hash.",
            "<strong>Why it costs nothing.</strong> Orthogonal maps are exactly the maps that preserve inner products, so losses based on inner products or cosine similarity do not change. Every orthogonal matrix is a product of Householder reflections, which makes U easy to train with stochastic gradient descent.",
            "<strong>Consistent gains.</strong> On CIFAR 10, NUS WIDE, MS COCO and ImageNet with AlexNet, H²Q improved every benchmark method relative to the same method without quantization: by 3.6% on average and up to 13.5% in mAP@k. Added to HyP², it gave the best result in all but two cases.",
            "<strong>Cheap.</strong> Learning the rotation took at most 3 minutes, and hashing up to one million embeddings took less than a second.",
        ],
        "scope": [
            "The no-cost argument needs a similarity loss that is invariant under orthogonal transformations.",
            "Experiments cover image retrieval with AlexNet and VGG-16 architectures. Other domains are left for future work.",
        ],
        "code": [("https://github.com/Lucas-Schwengber/h2q", "h2q", "Companion code for the paper.")],
        "links": [],
        "related": [],
    },
    {
        "slug": "safe-school-activities-covid",
        "group": "Causal Inference & Applied ML",
        "key": "genari2022quantifying",
        "title": "Quantifying protocols for safe school activities",
        "authors": ["Juliano Genari", "Guilherme Tegoni Goedert", "Sérgio H. A. Lira", "Krerley Oliveira",
                    "Adriano Barbosa", "Allysson Lima", "José Augusto Silva", "Hugo Oliveira",
                    "Maurício Maciel", "Ismael Ledoino", "Lucas Resende", "Edmilson Roque dos Santos",
                    "Dan Marchesin", "Claudio J. Struchiner", "Tiago Pereira"],
        "date": "2022/09/14",
        "journal": "PLOS ONE",
        "volume": "17", "issue": "9", "pages": ("e0273425", None),
        "doi": "10.1371/journal.pone.0273425",
        "keywords": ["COVID-19", "epidemiological modeling", "agent-based simulation", "schools",
                     "masks", "public health"],
        "summary": "Agent-based simulations quantify how masks, monitoring and vaccination change city-wide "
                   "COVID-19 infections when schools reopen.",
        "abstract": "By the peak of COVID-19 restrictions on April 8, 2020, up to 1.5 billion students across 188 countries were affected by the suspension of physical attendance in schools. Schools were among the first services to reopen as vaccination campaigns advanced. With the emergence of new variants and infection waves, the question now is to find safe protocols for the continuation of school activities. We need to understand how reliable these protocols are under different levels of vaccination coverage, as many countries have a meager fraction of their population vaccinated, including Uganda where the coverage is about 8%. We investigate the impact of face-to-face classes under different protocols and quantify the surplus number of infected individuals in a city. Using the infection transmission when schools were closed as a baseline, we assess the impact of physical school attendance in classrooms with poor air circulation. We find that (i) resuming school activities with people only wearing low-quality masks leads to a near fivefold city-wide increase in the number of cases even if all staff is vaccinated, (ii) resuming activities with students wearing good-quality masks and staff wearing N95s leads to about a threefold increase, (iii) combining high-quality masks and active monitoring, activities may be carried out safely even with low vaccination coverage. These results highlight the effectiveness of good mask-wearing. Compared to ICU costs, high-quality masks are inexpensive and can help curb the spreading. Classes can be carried out safely, provided the correct set of measures are implemented.",
        "problem": "<p>The paper asks which school protocols keep a city’s infections close to the level seen with schools closed, in classrooms with poor air circulation. It uses COMORBUSS, an agent-based simulator of disease spread through social interactions.</p>",
        "results": [
            "Reopening with low-quality masks only leads to a nearly fivefold city-wide increase in cases, even with all staff vaccinated.",
            "Good-quality masks for students and N95 masks for staff still lead to about a threefold increase.",
            "High-quality masks combined with active monitoring can make classes safe even with low vaccination coverage.",
        ],
        "scope": [
            "These are simulation results for classrooms with poor air circulation, relative to a baseline with schools closed.",
            "Mask filtration values are idealised manufacturer figures. Poor fit and misuse lower real-world protection.",
        ],
        "code": [("https://gitlab.com/ggoedert/comorbuss", "COMORBUSS",
                  "Simulator source code on GitLab. The version used in the paper is tagged Paper_Maragogi_Schools.")],
        "links": [
            ("https://abrasco.org.br/vacinacao-nao-e-suficiente-para-volta-as-aulas-estudo-indica-importancia-de-monitoramento-nas-escolas/", "Technical note (Portuguese)"),
            ("https://piaui.folha.uol.com.br/escola-aberta-risco-em-alta-matematica-da-covid/", "Piauí magazine article (Portuguese)"),
        ],
        "related": [],
    },
    {
        "slug": "geometallurgical-hilbert-kriging",
        "group": "Causal Inference & Applied ML",
        "key": "hoffimann2022modeling",
        "title": "Modeling Geospatial Uncertainty of Geometallurgical Variables with Bayesian Models and Hilbert–Kriging",
        "authors": ["Júlio Hoffimann", "José Augusto", "Lucas Resende", "Marlon Mathias", "Douglas Mazzinghy",
                    "Matheus Bianchetti", "Mônica Mendes", "Thiago Souza", "Vitor Andrade", "Tarcísio Domingues",
                    "Wesley Silva", "Ruberlan Silva", "Danielly Couto", "Elisabeth Fonseca", "Keila Gonçalves"],
        "date": "2022/08/12",
        "journal": "Mathematical Geosciences",
        "volume": "54", "issue": "7", "pages": ("1227", "1253"),
        "doi": "10.1007/s11004-022-10013-1",
        "closed": True,
        "keywords": ["geometallurgy", "geostatistics", "Hilbert–Kriging", "Bayesian models", "uncertainty quantification",
                     "mining", "compositional data"],
        "summary": "Bayesian models predict full probability distributions of ore processing properties from chemistry, "
                   "and Hilbert–Kriging interpolates those distributions across a mineral deposit.",
        "problem": "<p>Mine planning depends on how hard each block of rock will be to crush and grind. Laboratory tests of these properties, such as the drop weight test and the Bond work index, are far scarcer than chemical data. Assuming that such variables are Gaussian can give poor estimates of the uncertainty.</p>",
        "results": [
            "<strong>From chemistry to distributions.</strong> Bayesian models take chemical or mineralogical data as input and return a whole probability distribution for each property, not just a single value.",
            "<strong>From samples to blocks.</strong> Kriging in a Hilbert space then interpolates the distributions themselves, without requiring them to be Gaussian.",
            "<strong>Real data.</strong> Results from a real deposit suggest that the approach can be an alternative to geostatistical simulation.",
        ],
        "scope": [],
        "code": [], "links": [], "related": [],
    },
    {
        "slug": "multi-way-networks",
        "group": "Inference at Scale",
        "key": "resende2025polyads",
        "title": "Statistical Inference in Large Multi-way Networks",
        "authors": ["Lucas Resende", "Guillaume Lecué", "Lionel Wilner", "Philippe Choné"],
        "date": "2025/12/01",
        "note": "presented at IAAE 2026",
        "arxiv": "2512.02203", "arxiv_class": "econ.EM",
        "keywords": ["multi-way networks", "gravity models", "fixed effects", "incidental parameter problem",
                     "PPML", "sparse networks", "polyads"],
        "summary": "The Polyads estimator removes fixed effects instead of estimating them, giving "
                   "asymptotically unbiased inference in sparse multi-way networks.",
        "abstract": "We propose the Polyads estimator, a new method to estimate structural parameters in weighted multi-way networks while controlling for rich, arbitrary structures of fixed effects. The method is based on a series of classification tasks and is agnostic to both the number and structure of fixed effects. Unlike full maximum likelihood, our estimator does not suffer from the incidental parameter problem: it is consistent and satisfies a Central Limit Theorem with no asymptotic bias, even when some dimensions of the network are short. For sparsely connected networks, it is also computationally faster than PPML. We provide experimental evidence that our estimator yields more reliable confidence intervals, i.e., better empirical coverage, than PPML and its bias-correction strategies. These improvements hold even under model misspecification and are more pronounced in sparse settings. While PPML remains competitive in dense, low-dimensional data, our approach offers a robust alternative for multi-way models that scales efficiently with sparsity. We apply the method to French health insurance claims data to study how a 2017 physician fee reform affected the geography and gender composition of doctor-patient connections.",
        "problem": "<p>Trade flows, doctor visits and many other data are counts indexed by several dimensions, such as exporter, importer and year. Models control for unobserved differences with many fixed effects. Their number grows with the sample, which can bias the usual estimator, Poisson pseudo-maximum likelihood (PPML), and make its confidence intervals unreliable. This is the incidental parameter problem.</p>",
        "results": [
            "<strong>Fixed effects are removed, not estimated.</strong> A polyad is a group of 2<sup>D</sup> cells obtained by picking two values in each of the D dimensions. Within a polyad, some outcomes share the same sufficient statistics for the fixed effects, so their relative likelihood depends only on the structural parameter β.",
            "<strong>Consistency and asymptotic normality (Theorems 1 and 2).</strong> Under a Poisson model with bounded intensities and conditions on how active polyads overlap, the estimator is consistent and satisfies a central limit theorem with no asymptotic bias, for any number of dimensions.",
            "<strong>Reliable intervals in sparse data.</strong> In three-way simulations with very sparse networks, 95% confidence intervals from PPML had near-zero coverage. Polyads stayed close to 95%, including under negative binomial noise.",
            "<strong>Cost scales with realized links.</strong> Polyads are built by looping over pairs of positive edges, not over all potential links.",
            "<strong>Application.</strong> A 2017 fee increase for French general practitioners made patient–doctor connections less local: consultations with doctors in another city rose about 4 percentage points more than those within the same city. There was no clear evidence of a change in gender homophily.",
        ],
        "scope": [
            "Dependence between observations is captured only through fixed effects and observed covariates.",
            "The theory covers count data. The software also offers estimators for other outcomes.",
            "The method becomes slow in dense networks, where PPML is a better choice.",
        ],
        "code": [("https://github.com/lucasresenderc/polyads", "polyads",
                  "Python package for estimation and inference in sparse multi-way networks with fixed effects.")],
        "links": [("polyads.html", "Python package"), ("https://www.youtube.com/watch?v=Fjraee9ZT7w", "Talk")],
        "related": [],
    },
    {
        "title": "Bootstrap Inference for Fixed Effects in Network Formation",
        "group": "Inference at Scale",
        "authors": ["Lucas Resende", "Guillaume Lecué", "Lionel Wilner", "Philippe Choné"],
        "date": None,
        "summary": "Bootstrap methods for inference on the fixed effects of network formation models.",
        "code": [], "links": [],
    },
    {
        "slug": "primary-care-gatekeeping",
        "group": "Causal Inference & Applied ML",
        "key": "resende2026primary",
        "title": "Evaluating primary care gatekeeping policy via foundation models",
        "authors": ["Lucas Resende", "Meilame Tayebjee", "Guillaume Lecué", "Philippe Choné"],
        "equal": 2,
        "date": "2026",
        "keywords": ["off-policy evaluation", "primary care", "gatekeeping", "public health", "foundation models",
                     "causal inference", "médecin traitant", "SNDS"],
        "summary": "A foundation model of patient histories and doubly robust off-policy evaluation estimate what "
                   "would happen if nearly everyone in France had a designated primary care doctor.",
        "abstract": "Primary care is the foundation of healthcare resilience, yet quantifying its impact on a population’s health remains a challenge due to the high-dimensional complexity of health trajectories. Here, we present a population-wide off-policy evaluation (OPE) of primary care provider (PCP) access using the exhaustive French National Health Insurance database. By modeling human health as a Markovian state-space – where dense patients’ medical pathway representations obtained from a foundation model capture the semantic richness of longitudinal history – we evaluate alternative policies for PCP coverage in France. Our findings demonstrate that anchored PCP access significantly reduces the risk of hospitalizations and has a nuanced impact in emergencies and deaths: patients with diabetes, ischemic heart disease, hypertension, and atherosclerosis benefit from PCP access while patients with cancer and older people appear to have an increase in emergencies and deaths. This study provides a framework for optimizing national resource allocation by treating primary care as a systemic stabilizer.",
        "problem": "<p>Since 2004, patients in France are encouraged to declare a <em>médecin traitant</em>, a primary care doctor who coordinates their care and refers them to specialists. In 2017–2018, coverage among adults was about 91%. The paper asks how emergency visits, hospitalizations and deaths would change if coverage rose to 99%.</p>",
        "results": [
            "<strong>Method.</strong> A Transformer trained on about 8 billion events from the French national health data system (SNDS, 2016–2018) turns each patient’s history into a vector at the start of every quarter. That vector is the state of a Markov decision process, having a primary care doctor is the action, and a doubly robust estimator with cross-fitting gives the value of the 99% policy for 53 million adults.",
            "<strong>Fewer hospitalizations.</strong> Over two years, the policy is estimated to reduce hospitalizations by about 0.5%. Estimates are negative in every age group, for both sexes and for all chronic conditions studied.",
            "<strong>Mixed effects on emergencies and deaths.</strong> Overall, emergency visits rise by about 100,000 (0.2%) and deaths by about 1,500 (0.1%). Deaths fall by about 3,800 among men and rise by about 5,300 among women. They also rise among people aged 80 or older.",
            "<strong>Benefits for several chronic conditions.</strong> All three outcomes improve for patients with type 1 or type 2 diabetes, ischemic heart disease, hypertension, atherosclerosis or chronic kidney disease, among others.",
        ],
        "scope": [
            "This is a working paper: the results have not been peer reviewed and may change.",
            "The causal reading requires that patient histories capture everything that affects both having a primary care doctor and health. Lifestyle, socioeconomic status and health literacy are not observed directly.",
            "The data cover only three years, which limits conclusions about slow-developing conditions.",
            "Estimates extrapolate for groups that rarely have a primary care doctor, and the confidence intervals rely on asymptotic assumptions that cannot be checked directly.",
        ],
        "code": [],
        "links": [("https://guillaume-lecue.faculty.essec.edu/graph4health", "Graph4Health project")],
        "related": [],
    },
]


GROUPS = ["Robust Statistics", "Inference at Scale", "Causal Inference & Applied ML"]


def page_of(p):
    return f"papers/{p['slug']}.html"


def linked(name):
    return f'<a href="{PEOPLE[name]}">{escape(name)}</a>' if name in PEOPLE else escape(name)


def author_list(p):
    # The first p["equal"] authors contributed equally.
    return ", ".join((f"<strong>{escape(a)}</strong>" if a == ME else linked(a)) + ("*" if i < p.get("equal", 0) else "")
                     for i, a in enumerate(p["authors"]))


def bibtex(p):
    # Double braces keep the capitalisation of titles.
    fields = [("title", "{" + p["title"] + "}"), ("author", " and ".join(p["authors"])), ("year", p["date"][:4])]
    if "journal" in p:
        first, last = p["pages"]
        fields += [("journal", p["journal"]), ("volume", p["volume"]), ("number", p["issue"]),
                   ("pages", f"{first}--{last}" if last else first), ("doi", p["doi"]),
                   ("url", "https://doi.org/" + p["doi"])]
    if "arxiv" in p:
        fields += [("eprint", p["arxiv"]), ("archivePrefix", "arXiv"), ("primaryClass", p["arxiv_class"])]
        if "journal" not in p:
            fields.append(("url", "https://arxiv.org/abs/" + p["arxiv"]))
    kind = "article" if "journal" in p else "misc" if "arxiv" in p else "unpublished"
    if kind == "unpublished":
        fields += [("note", "Working paper"), ("url", SITE + page_of(p))]
    return f"@{kind}{{{p['key']},\n" + "".join(f"  {k} = {{{v}}},\n" for k, v in fields) + "}\n"


def venue(p):
    if "journal" in p:
        first, last = p["pages"]
        return f"{p['journal']} {p['volume']}({p['issue']}), {f'{first}–{last}' if last else first}"
    return f"arXiv preprint arXiv:{p['arxiv']}" if "arxiv" in p else "Working paper"


def main_url(p):
    if "doi" in p:
        return "https://doi.org/" + p["doi"]
    return "https://arxiv.org/abs/" + p["arxiv"] if "arxiv" in p else SITE + page_of(p)


def citation_html(p):
    a = [linked(name) for name in p["authors"]]
    names = a[0] if len(a) == 1 else ", ".join(a[:-1]) + " and " + a[-1]
    return names + escape(f" ({p['date'][:4]}). {p['title']}. {venue(p)}. {main_url(p)}")


def meta_tags(p):
    tags = [("citation_title", p["title"])] + [("citation_author", a) for a in p["authors"]]
    tags.append(("citation_publication_date", p["date"]))
    if "journal" in p:
        first, last = p["pages"]
        tags += [("citation_journal_title", p["journal"]), ("citation_volume", p["volume"]),
                 ("citation_issue", p["issue"]), ("citation_firstpage", first)]
        if last:
            tags.append(("citation_lastpage", last))
    if "doi" in p:
        tags.append(("citation_doi", p["doi"]))
    if "arxiv" in p:
        tags.append(("citation_arxiv_id", p["arxiv"]))
    tags += [("citation_language", "en"), ("citation_abstract_html_url", SITE + page_of(p))]
    return "\n".join(f'    <meta name="{k}" content="{escape(v)}">' for k, v in tags)


def json_ld(p):
    url = SITE + page_of(p)
    same = []
    if "doi" in p:
        same.append("https://doi.org/" + p["doi"])
    if "arxiv" in p:
        same.append("https://arxiv.org/abs/" + p["arxiv"])
    article = {
        "@type": "ScholarlyArticle", "@id": url + "#article", "url": url,
        "headline": p["title"], "name": p["title"], "abstract": p.get("abstract", p["summary"]),
        "author": [{"@type": "Person", "@id": SITE + "#person", "name": a, "url": SITE, "sameAs": ORCID}
                   if a == ME else {"@type": "Person", "name": a, **({"url": PEOPLE[a]} if a in PEOPLE else {})} for a in p["authors"]],
        "datePublished": p["date"].replace("/", "-"), "inLanguage": "en",
        "keywords": p["keywords"],
    }
    if same:
        article["sameAs"] = same
        if not p.get("closed"):  # every other public paper so far is CC BY 4.0
            article["license"] = "https://creativecommons.org/licenses/by/4.0/"
    else:
        article["creativeWorkStatus"] = "Working paper"
    if "journal" in p:
        article["isPartOf"] = {"@type": "PublicationIssue", "issueNumber": p["issue"], "isPartOf": {
            "@type": "PublicationVolume", "volumeNumber": p["volume"],
            "isPartOf": {"@type": "Periodical", "name": p["journal"]}}}
        first, last = p["pages"]
        article["pagination"] = f"{first}-{last}" if last else first
    code = [{"@type": "SoftwareSourceCode", "name": name, "codeRepository": href, "description": note,
             "citation": {"@id": url + "#article"}} for href, name, note in p["code"]]
    text = json.dumps({"@context": "https://schema.org", "@graph": [article] + code}, ensure_ascii=False, indent=2)
    return text.replace("</", "<\\/")


def button(href, icon, label, primary=False):
    return f'<a href="{escape(href)}" class="btn{" primary" if primary else ""}"><i class="{icon}"></i> {escape(label)}</a>'


def buttons(p, root=""):
    """Same links in the same order for every paper: journal, arXiv, code, extras."""
    out = []
    if "doi" in p:
        out.append(button("https://doi.org/" + p["doi"], "fas fa-bookmark", "Journal"))
    if "arxiv" in p:
        out.append(button("https://arxiv.org/abs/" + p["arxiv"], "ai ai-arxiv", "arXiv"))
    for href, _, _ in p["code"]:
        out.append(button(href, "fab fa-gitlab" if "gitlab.com" in href else "fab fa-github", "Code"))
    for href, label in p["links"]:
        out.append(button(href if href.startswith("http") else root + href, "fas fa-link", label))
    return out


def card(p):
    title = escape(p["title"])
    links = buttons(p)
    if "slug" in p:
        title = f'<a href="{page_of(p)}">{title}</a>'
        links.insert(0, button(page_of(p), "fas fa-book-open", "Summary & citation", primary=True))
    where = p["journal"] if "journal" in p else "Preprint" if "arxiv" in p else "Working paper"
    if "note" in p:
        where += ", " + p["note"]
    row = f'\n                <div class="inline-links">{" ".join(links)}</div>' if links else ""
    return f"""        <article class="pub">
            <div class="pub-year">{(p['date'] or '')[:4] or 'Draft'}</div>
            <div>
                <h4 class="pub-title">{title}</h4>
                <div class="pub-authors">{author_list(p)}</div>
                <div class="pub-venue">{escape(where)}</div>
                <p class="pub-summary">{escape(p['summary'])}</p>{row}
            </div>
        </article>
"""


def paper_list():
    out = ""
    for g in GROUPS:
        rows = sorted((p for p in PAPERS if p["group"] == g), key=lambda p: p["date"] or "0", reverse=True)
        out += f"        <h3>{escape(g)}</h3>\n" + "".join(map(card, rows)) + "\n"
    return out


def render(p, by_slug):
    e = escape
    links = buttons(p, root="../")
    if "arxiv" in p:
        k = 2 if "doi" in p else 1
        links[k:k] = [button("https://arxiv.org/html/" + p["arxiv"], "fas fa-file-alt", "Full text"),
                      button("https://arxiv.org/pdf/" + p["arxiv"], "fas fa-file-pdf", "PDF")]
    equal = '\n        <div class="page-meta">* These authors contributed equally.</div>' if p.get("equal") else ""
    unpublished = "" if "doi" in p or "arxiv" in p else "\n        <p>The manuscript is not public yet. Please contact the authors for details.</p>"

    items = lambda xs: "\n".join(f"            <li>{x}</li>" for x in xs)
    abstract = scope = ""
    if "abstract" in p:
        abstract = f"""    <section id="abstract">
        <h2>Abstract</h2>
        <div class="panel"><p>{e(p['abstract'])}</p></div>{unpublished}
    </section>

"""
    if p["scope"]:
        scope = f"""    <section id="scope">
        <h2>Assumptions and limitations</h2>
        <ul class="doc-list">
{items(p['scope'])}
        </ul>
    </section>
"""
    code = ""
    if p["code"]:
        code = "\n    <section id=\"code\">\n        <h2>Code</h2>\n        <ul class=\"doc-list\">\n" + items(
            f'<a href="{e(h)}">{e(h.split("://")[1])}</a>: {e(note)}' for h, _, note in p["code"]) + "\n        </ul>\n    </section>\n"
    related = ""
    if p["related"]:
        related = "\n    <section id=\"related\">\n        <h2>Related papers</h2>\n        <ul class=\"doc-list\">\n" + items(
            f'<a href="{s}.html">{e(by_slug[s]["title"])}</a>' for s in p["related"]) + "\n        </ul>\n    </section>\n"

    return f"""<!DOCTYPE html>
<!-- Generated by _build/build.py: edit that file, not this one. -->
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{e(p['title'])} | {ME}</title>
    <meta name="description" content="{e(p['summary'])}">
    <link rel="canonical" href="{SITE}{page_of(p)}">
    <meta property="og:type" content="article">
    <meta property="og:title" content="{e(p['title'])}">
    <meta property="og:description" content="{e(p['summary'])}">
    <meta property="og:url" content="{SITE}{page_of(p)}">
{meta_tags(p)}
    <link rel="icon" type="image/png" href="../fav.png" sizes="32x32">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/jpswalsh/academicons@1.9.2/css/academicons.min.css">
    <link rel="stylesheet" href="../styles.css">
    <script type="application/ld+json">
{json_ld(p)}
    </script>
</head>
<body>
<main class="container">
    <header class="page-header">
        <a href="../index.html#research" class="back-link"><i class="fas fa-arrow-left"></i> Back to Research</a>
        <h1>{e(p['title'])}</h1>
        <div class="page-meta">{author_list(p)}</div>{equal}
        <div class="page-venue">{e(venue(p))} ({p['date'][:4]}){', ' + e(p['note']) if 'note' in p else ''}</div>
        <div class="inline-links">
            {(chr(10) + '            ').join(links)}
        </div>
    </header>

    <section id="summary">
        <h2>In one sentence</h2>
        <p class="lead">{e(p['summary'])}</p>
    </section>

{abstract}    <section id="problem">
        <h2>The problem</h2>
        {p['problem']}
    </section>

    <section id="results">
        <h2>Main results</h2>
        <ul class="doc-list">
{items(p['results'])}
        </ul>
    </section>

{scope}{code}
    <section id="cite">
        <h2>How to cite</h2>
        <p>{citation_html(p)}</p>
        <pre class="citation-block">{e(bibtex(p))}</pre>
        <p><a href="../publications.bib">BibTeX for all papers</a></p>
    </section>
{related}
    <footer class="footnote-quote"><a href="../index.html">← {ME}’s homepage</a></footer>
</main>
</body>
</html>
"""


def main():
    by_slug = {p["slug"]: p for p in PAPERS if "slug" in p}
    (ROOT / "papers").mkdir(exist_ok=True)
    for p in by_slug.values():
        (ROOT / page_of(p)).write_text(render(p, by_slug), encoding="utf-8")

    index = ROOT / "index.html"
    start, end = "<!-- papers:start (generated by _build/build.py) -->\n", "        <!-- papers:end -->"
    before, rest = index.read_text(encoding="utf-8").split(start)
    index.write_text(before + start + paper_list() + end + rest.split(end)[1], encoding="utf-8")

    newest = sorted(by_slug.values(), key=lambda p: p["date"], reverse=True)
    (ROOT / "publications.bib").write_text("\n".join(map(bibtex, newest)), encoding="utf-8")

    urls = [SITE] + [SITE + page_of(p) for p in newest] + [SITE + "polyads.html", SITE + "trimmed-means.html", SITE + "files/notas_al.pdf"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    print(f"Wrote {len(by_slug)} paper pages, the homepage list, publications.bib and sitemap.xml")


if __name__ == "__main__":
    main()
