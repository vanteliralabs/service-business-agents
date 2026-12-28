# Maintain the kit

The roles, practice files and templates at the repository root are the editable originals. The complete download includes the workbook, setup guide and shared files. Smaller downloads include only their selected roles, practice blocks and common templates.

1. Edit the affected role, its matching numbered case and key, and the row in `templates/Functions.csv`. Keep the same two-digit ID. Use fictional evidence and preserve the human decision.
2. Run `python3 tools/build.py` at the repository root with Python 3.9 or later. The script uses the standard library and writes README.md and the contents of downloads/. Edit the template in tools/ for README changes.
3. Run `python3 tools/build.py --check`. Test one role, a mixed selection and the full download. Check the selected IDs, open the ZIP and confirm the workbook fields are blank. Test the practice case and a stopping case with a human reviewer.
4. Review the changes and publish the sources and regenerated files together. Never commit completed settings, examples from real clients, private logs or credentials.

The picker ZIP contains a single offline HTML file. It builds a ZIP in the browser without a server or external scripts. Its “Select all” gives the 12 role packs. Use the separate complete download for the business guides, full templates and workbook.

## Oscar · Role 09

The approved standalone Oscar archive in downloads/ is the source for this role. Inspect every file in a new edition for private data and confirm the intended release before replacing it. The build preserves the seven original files, mirrors Oscar.md to the existing role link, and inserts the Friday case and reviewer’s key in the shared practice guides. It bundles Oscar’s files only when role 09 is included. Do not edit the generated mirrors separately.

Before releasing an update, compare the seven files with the standalone ZIP. Check the full kit, role 09 on its own, a mixed selection with Oscar and one without him. Confirm that the two CSVs still match the practice block.
