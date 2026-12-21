# Literature by parameter

These readings come from the project's source survey and proof citations.
The [theorem index](theorems.md) identifies the project's own claims.
The [definitions](definitions.md) fix the conventions used in this repository.

| Family | Reading | How it enters the argument |
| --- | --- | --- |
| [Parity Path and Grid](families/parity-path-grid/README.md) | [Erickson, Graph Minors, §12.3](https://jeffe.cs.illinois.edu/teaching/comptop/2009/notes/graph-minors.pdf#page=4) and [Harvey and Wood, Parameters Tied to Treewidth, Lemma 12](https://users.monash.edu.au/~davidwo/papers/TiedTreewidth.pdf#page=11) | Grid witnesses give width lower bounds. C24 relates treewidth and branchwidth. |
| [Word](families/word/README.md) | [Gaspers and Szeider, Backdoors to Satisfaction](https://cgi.cse.unsw.edu.au/~sergeg/papers/backdoor-survey.pdf#page=3) and [Dilkina, Gomes and Sabharwal, Backdoors in the Context of Learning](https://www.cs.cornell.edu/~bistra/papers/dilkinaBackdoorsLrngSAT09.pdf#page=4) | Compare assignment quantifiers and the extra assumptions required when clauses can be learned. |
| [Groups](families/groups/README.md) and [Cycles](families/cycles/README.md) | [Singh et al., Definitions 6–7](https://arxiv.org/html/2603.26286v4) | C26 distinguishes the last summary from the previous clauses needed to justify one step. The project fixes the partition before optimizing. |
| [Pigeonhole](families/pigeonhole/README.md) | [Ben-Sasson and Wigderson, Short Proofs Are Narrow](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/B-SW99/final.pdf#page=8) and [From Small Space to Small Width in Resolution](https://jakobnordstrom.se/docs/publications/SpaceGeqWidth_ToCL.pdf#page=4) | C21 counts surviving variables before using a width–length tradeoff. C25 treats clause space separately. |
| [Sharing](families/sharing/README.md) | [Tutte's perfect matching theorem, lecture notes](https://www.math.ias.edu/~lurie/155notes/lecture34.pdf#page=1) | Compare disjoint obstructions with the matching argument in the Distributed proof. |
| [Signs](families/signs/README.md) | [Zulkoski et al., Definitions 1–2](https://arxiv.org/pdf/1706.08611v1#page=4) | The counting arguments in C30 and C32 specify how to count pairs with several candidate pivots. |
| [Community](families/community/README.md) | [Ansótegui, Giráldez-Cru and Levy, The Community Structure of SAT Formulas](https://www.iiia.csic.es/media/filer_public/f6/29/f629d98c-a5cd-4aa6-a2e9-aac2165b714a/4882.pdf#page=3) | Use clause-normalized variable graph weights and distinguish a partition score from the optimum. |
| [Frames](families/frames/README.md) | [Kiyomi, Okamoto and Otachi, On the treewidth of toroidal grids](https://www.sciencedirect.com/science/article/pii/S0166218X15003133) | The Grid argument transfers the toroidal lower bound through an incidence subdivision inside a frame. |
