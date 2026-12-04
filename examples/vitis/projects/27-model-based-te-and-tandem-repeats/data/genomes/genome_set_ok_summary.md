# Problem-free reference genome set used for this project design

This table is the problem-free subset of a larger assembly catalogue (776 rows in the source list; 619 were removed because of catalogue problems). The 157 assemblies kept here have a current NCBI record or a formal GWH record, no catalogue conflict flags, and an assembly size that agrees with the official record (where both values exist) and is not an extreme outlier relative to other assemblies of the same species.

A local-copy flag in the source catalogue is as declared in that catalogue. It has not been re-checked on disk for this package. Annotation flags (gff / protein / NCBI annotated) are likewise as declared in the catalogue, not re-checked against files.

The compact table is [`genome_set_ok_compact.tsv`](genome_set_ok_compact.tsv). Columns: accession, species, genus, assembly_name, level, size_Mb, haplotype, source, t2t_declared, annotation_declared, catalogue_id.

## Counts

- Assemblies: 157
- Sources: NCBI 149; GWH 8
- Assembly level: Chromosome 111; Scaffold 27; Contig 16; Complete 2; Complete Genome 1
- Telomere-to-telomere as declared: 5 yes, 152 no
- Haplotype label present: 67 (hap1 41, hap2 26); 90 rows have no haplotype label
- Annotation as declared: gff and protein declared for 12 assemblies; 145 have none declared in the catalogue (some of these may still carry an NCBI annotation flag in the annotation_declared column)

## Size range

- All 157 have a size in Mb
- Minimum 281.70 Mb (*Cissus quadrangularis*, scaffold assembly)
- Median 516.51 Mb
- Maximum 3111.49 Mb (*Tetrastigma voinierianum*)

*Tetrastigma* assemblies are much larger than *Vitis* (about 1.5–3.1 Gb versus a *Vitis* range of about 318–1,021 Mb). *Cissus quadrangularis* has two assemblies whose sizes differ by about two-fold (281.70 Mb, scaffold, versus 679.24 Mb, chromosome). That contrast is retained because each record is formally valid; both should be treated with care in any size or TE-content comparison.

## By genus

| Genus | Assemblies | Named species or hybrids in the table | Size range (Mb) |
|---|---:|---:|---|
| *Vitis* | 139 | 40 | 317.53–1021.09 |
| *Muscadinia* | 7 | 1 | 393.82–462.82 |
| *Tetrastigma* | 6 | 5 | 1541.55–3111.49 |
| *Cissus* | 3 | 2 | 281.70–679.24 |
| *Ampelopsis* | 1 | 1 | 608.31 |
| *Parthenocissus* | 1 | 1 | 590.43 |

## By species or hybrid name (as in the catalogue)

| Species or hybrid name | N | Size range (Mb) | Median (Mb) | Levels | T2T declared | gff declared |
|---|---:|---|---:|---|---:|---:|
| Vitis vinifera | 38 | 356.33–1015.99 | 494.51 | Complete Genome 1, Chromosome 19, Scaffold 11, Contig 7 | 3 | 4 |
| Vitis cinerea var. helleri x Vitis riparia | 10 | 489.48–1018.42 | 516.61 | Chromosome 10 | 0 | 0 |
| Vitis cinerea var. helleri x Vitis rupestris | 10 | 474.81–1006.56 | 511.41 | Chromosome 8, Contig 1, Scaffold 1 | 0 | 0 |
| Vitis heyneana | 9 | 512.89–543.50 | 517.64 | Chromosome 9 | 0 | 0 |
| Muscadinia rotundifolia | 7 | 393.82–462.82 | 444.00 | Chromosome 6, Scaffold 1 | 0 | 1 |
| Vitis riparia | 7 | 498.27–518.86 | 503.09 | Chromosome 7 | 0 | 1 |
| Vitis bryoniifolia var. bryoniifolia | 5 | 516.30–545.11 | 529.03 | Chromosome 5 | 0 | 0 |
| Vitis wuhanensis | 5 | 517.53–544.85 | 528.55 | Chromosome 5 | 0 | 0 |
| Vitis amurensis | 4 | 517.94–615.43 | 604.56 | Chromosome 4 | 0 | 1 |
| Vitis sinocinerea | 4 | 515.44–547.91 | 546.34 | Chromosome 4 | 0 | 0 |
| Vitis x champinii | 3 | 472.17–517.87 | 492.30 | Chromosome 1, Contig 1, Scaffold 1 | 0 | 0 |
| Vitis x doaniana | 3 | 470.36–545.61 | 471.96 | Chromosome 2, Scaffold 1 | 0 | 0 |
| Cissus quadrangularis | 2 | 281.70–679.24 | 679.24 | Scaffold 1, Chromosome 1 | 0 | 1 |
| Tetrastigma voinierianum | 2 | 2458.91–3111.49 | 3111.49 | Contig 2 | 0 | 1 |
| Vitis cinerea var. helleri x Vitis vinifera | 2 | 526.29–526.30 | 526.30 | Chromosome 2 | 0 | 0 |
| Vitis davidii | 2 | 526.78–530.10 | 530.10 | Chromosome 2 | 0 | 0 |
| Vitis hybrid cultivar | 2 | 575.59–610.84 | 610.84 | Scaffold 2 | 0 | 0 |
| Vitis labrusca | 2 | 483.40–570.62 | 570.62 | Chromosome 1, Scaffold 1 | 0 | 0 |
| Vitis labrusca x Vitis berlandieri | 2 | 502.90–509.37 | 509.37 | Chromosome 2 | 0 | 0 |
| Vitis labrusca x Vitis riparia | 2 | 490.59–504.17 | 504.17 | Chromosome 2 | 0 | 0 |
| Vitis piasezkii | 2 | 514.70–578.69 | 578.69 | Chromosome 2 | 0 | 1 |
| Vitis pseudoreticulata | 2 | 522.28–526.52 | 526.52 | Chromosome 2 | 0 | 0 |
| Vitis pseudoreticulata x Vitis vinifera | 2 | 500.75–523.66 | 523.66 | Chromosome 2 | 0 | 0 |
| Vitis retordii | 2 | 533.26–541.28 | 541.28 | Complete 2 | 2 | 0 |
| Vitis riparia x Vitis cinerea | 2 | 501.56–618.35 | 618.35 | Scaffold 2 | 0 | 0 |
| Vitis rupestris | 2 | 497.82–607.13 | 607.13 | Chromosome 1, Scaffold 1 | 0 | 0 |
| Ampelopsis glandulosa | 1 | 608.31 | 608.31 | Chromosome | 0 | 0 |
| Cissus rotundifolia | 1 | 371.05 | 371.05 | Chromosome | 0 | 1 |
| Parthenocissus tricuspidata | 1 | 590.43 | 590.43 | Chromosome | 0 | 0 |
| Tetrastigma harmandii | 1 | 2008.37 | 2008.37 | Contig | 0 | 0 |
| Tetrastigma loheri | 1 | 1541.55 | 1541.55 | Contig | 0 | 0 |
| Tetrastigma magnum | 1 | 2376.55 | 2376.55 | Contig | 0 | 0 |
| Tetrastigma scariosum | 1 | 1674.81 | 1674.81 | Contig | 0 | 1 |
| Vitis adenoclada | 1 | 498.27 | 498.27 | Chromosome | 0 | 0 |
| Vitis aestivalis | 1 | 432.76 | 432.76 | Contig | 0 | 0 |
| Vitis aestivalis var. linsecomii x Vitis rupestris | 1 | 608.41 | 608.41 | Scaffold | 0 | 0 |
| Vitis bellula | 1 | 520.25 | 520.25 | Chromosome | 0 | 0 |
| Vitis betulifolia | 1 | 541.14 | 541.14 | Chromosome | 0 | 0 |
| Vitis chunganensis | 1 | 526.25 | 526.25 | Chromosome | 0 | 0 |
| Vitis cinerea | 1 | 497.85 | 497.85 | Scaffold | 0 | 0 |
| Vitis cinerea x Vitis riparia | 1 | 539.62 | 539.62 | Scaffold | 0 | 0 |
| Vitis flexuosa | 1 | 525.93 | 525.93 | Chromosome | 0 | 0 |
| Vitis labrusca x Vitis vinifera | 1 | 505.81 | 505.81 | Chromosome | 0 | 0 |
| Vitis lanceolatifoliosa | 1 | 522.95 | 522.95 | Chromosome | 0 | 0 |
| Vitis riparia x Vitis rupestris | 1 | 1021.09 | 1021.09 | Chromosome | 0 | 0 |
| Vitis romanetii | 1 | 520.44 | 520.44 | Chromosome | 0 | 0 |
| Vitis vinifera subsp. sylvestris | 1 | 317.53 | 317.53 | Scaffold | 0 | 0 |
| Vitis wilsoniae | 1 | 525.60 | 525.60 | Chromosome | 0 | 0 |
| Vitis x labruscana x Vitis vinifera | 1 | 490.14 | 490.14 | Scaffold | 0 | 0 |
| Vitis yunnanensis | 1 | 549.01 | 549.01 | Chromosome | 0 | 0 |

Some of the larger *Vitis* sizes (near 1 Gb) are consistent with unphased or combined diploid assemblies rather than a single haplotype; the compact table should be read together with the haplotype and assembly-level columns before any split into training and test sets.

## How this set can be used in a project plan

- Lineage structure: *Vitis* (cultivated *V. vinifera*, wild *Vitis*, and interspecific hybrids), *Muscadinia*, and four other Vitaceae genera (*Tetrastigma*, *Cissus*, *Ampelopsis*, *Parthenocissus*).
- Held-out tests can be split by genus, by wild versus cultivated *Vitis*, or by named species, so that closely related haplotypes do not leak into both training and test sets.
- Chromosome-level and declared T2T assemblies are the natural core for landscape, dating, and centromere-adjacent work; scaffold and contig assemblies remain useful for family discovery and for genome-size comparisons if quality is stated.
- Official gene annotation is declared for only a minority of rows; analyses that need genes should say how missing annotation will be handled, or should be restricted to the annotated subset.
