# Scope of the downloaded genome catalogue

The public initial screen for this project has 669 catalogue rows. After a problem-only filter, 157 assemblies remain as the core analysis set ([`genome_set_ok_compact.tsv`](genome_set_ok_compact.tsv)). The other 512 rows were removed and are listed, with reasons, in [`catalogue_dropped_512_reasons.tsv`](catalogue_dropped_512_reasons.tsv). They are supplementary context for scope, not the core analysis set. The public screen is 669 = 157 kept + 512 dropped.

Annotation flags in the source catalogue are as declared in that catalogue. They have not been re-checked against the deposited files for this package.

## Why 512 rows were removed

A row was kept only if it had a verified official accession in a current NCBI record or a formal GWH record, had no catalogue conflict, and had a usable assembly size that did not fail the size rules below. One row may carry more than one reason, so the counts sum to more than 512.

| Reason (short) | Rows | What it means |
|---|---:|---|
| Missing assembly size | 262 | The catalogue size field was empty (even if NCBI had a size, the catalogue field was still incomplete). |
| No accession | 201 | No official accession to check. |
| No accession, candidate only | 180 | A name-based NCBI candidate exists but is not a verified accession (subset of the 201). |
| GWH record not found | 159 | A GWH identifier was not present as a complete record in the saved GWH snapshot. |
| File name and accession disagree | 101 | The fasta file name and the accession are not the same identifier. |
| GWH and NCBI pairing unresolved | 100 | A GWH fasta was paired with an NCBI accession without an official cross-reference (also counted under file-name disagreement). |
| Size far from same-species median | 70 | Size was below 0.5 times or above 2.2 times the median of the named species (or genus, if the species had fewer than five sized records). |
| No NCBI or GWH authority record | 63 | The identifier is not a current NCBI or formal GWH record (for example a record from another repository with no authority snapshot). |
| File too small | 46 | Fasta smaller than 5 Mb (possible organelle or truncated file). |
| Directory without sequence | 20 | The listed directory had no sequence file. |
| Duplicate path, duplicate accession, multiple versions, NCBI conflict, non-current NCBI, or NCBI record not found | 2+2+2+1+1+1 | Catalogue identity or status problems. The last 1 is V0458: the NCBI dataset report was empty. |

Size versus the official NCBI length disagreed in 0 rows among those that had both values (tolerance: 1% relative and 0.01 Mb absolute). File-byte versus size checks also failed in 0 uncompressed rows.

Five kept assemblies (one *Ampelopsis*, two *Cissus quadrangularis*, one *Cissus rotundifolia*, one *Parthenocissus*) were not tested against a same-species or same-genus median because fewer than five named, sized records were available. The two *Cissus quadrangularis* assemblies differ by about two-fold in size and should be treated with care.

The dropped rows must not be treated as a clean analysis set. They may still be mentioned when discussing how wide the original download list is, or when stating why a particular published assembly is absent from the core set.
