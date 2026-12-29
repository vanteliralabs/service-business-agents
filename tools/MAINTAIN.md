# Maintain the kit

The roles, practice files and templates at the repository root are the editable originals. The complete download includes the workbook, setup guide and shared files. Smaller downloads include only their selected roles, practice blocks and common templates.

1. Edit the affected role, its matching numbered case and key, and the row in `templates/Functions.csv`. Keep the same two-digit ID. Use fictional evidence and preserve the human decision.
2. Run `python3 tools/build.py` at the repository root with Python 3.9 or later. The script uses the standard library and writes README.md and the contents of downloads/. Edit the template in tools/ for README changes.
3. Run `python3 tools/build.py --check`. Test one role, a mixed selection and the full download. Check the selected IDs, open the ZIP and confirm the workbook fields are blank. Test the practice case and a stopping case with a human reviewer.
4. Review the changes and publish the sources and regenerated files together. Never commit completed settings, examples from real clients, private logs or credentials.

The picker ZIP contains a single offline HTML file. It builds a ZIP in the browser without a server or external scripts. Its “Select all” gives the 12 role packs. Use the separate complete download for the business guides, full templates and workbook.

## Download names

Use [downloads.json](downloads.json) to match a job title and short label to each fixed role ID. Keep the internal instruction paths stable. The current files are in [downloads/by-role](../downloads/by-role/). The builder writes identical copies at the earlier raw URLs under downloads/ to keep shared links working. Stage the 45 current files only. Keep the older English aliases out of the release.

The Spanish and French editions are localized adaptations. Each folder in [locales](../locales/) includes its job catalog, reusable instructions, templates, exercises, standalone Oscar files and a blank ten-page workbook with the same 63 fields. Keep filenames and translated role descriptions together in each catalog. The English kit uses the root sources. All three editions share the same offline picker template with translated labels. Test the same change in all three languages. Verify that each role holds the same ambiguous or unauthorized cases and that the amounts, dates and evidence IDs agree.

The ZIPs keep the same navigation filenames across editions. Start with `START-HERE.md`. The selected language determines the text of the instructions, practice, templates, setup interview and workbook. Keep the two-letter suffix on French and Spanish downloads. Each edition offers 12 single roles, standalone Oscar, the full kit and the offline picker.

One role uses its numbered filename. Mixed selections use the short labels in ID order, such as `ai-team_billing_oscar-bookkeeping_finance.zip`. Selecting all in the offline picker creates `all-12-agent-practice-kits.zip`. The separate complete kit includes the workbook. When names change, check the website picker and reporting against the same list.

The six planned roles have a short public description only. Keep their files, instructions, practice materials and implementation details out of this repository and all free downloads.

## Oscar · Role 09

The approved standalone Oscar archive in downloads/ is the source for this role. Inspect every file in a new edition for private data and confirm the intended release before replacing it. The build preserves the seven original files, mirrors Oscar.md to the existing role link, and inserts the Friday case and reviewer’s key in the shared practice guides. It bundles Oscar’s files only when role 09 is included. Do not edit the generated mirrors separately.

Before releasing an update, compare the seven files with the standalone ZIP. Check the full kit, role 09 on its own, a mixed selection with Oscar and one without him. Confirm that the two CSVs still match the practice block.

## Versioned downloads

Run **Prepare free agent downloads** on reviewed main with a new tag such as `agents-v1.1.0`. This manual workflow checks the existing build and stages a draft with the 12 numbered ZIPs, standalone Oscar, the complete pack and offline picker in each language. Merging code does not publish a release. Never reuse a tag or overwrite assets.

1. Inspect the draft, including the seven standalone Oscar files. Download and open a numbered role, the full pack and the offline picker. Publish only after review.
2. From a clean checkout matching the published version with GitHub CLI available, run `python3 tools/release.py activate agents-v1.1.0` with the actual tag. It verifies all 45 published ZIPs byte for byte. Review and commit the generated README and `tools/download-release.txt` together. The ZIPs and their internal raw links stay unchanged.
3. Use the same approved tag for any external download buttons. Until activation, the README uses working raw URLs. For rollback, remove the tag file, rerun `python3 tools/build.py` and review the generated links. Keep old releases available to existing readers.
4. When preparing a new edition, explicitly decide whether to keep README downloads on the previous release or switch back to raw links during review. Each release asset has its own cumulative counter. The offline picker sends no telemetry.
