#!/usr/bin/env bash
# Downloads the Gift and Bliss Supplies documents. They are part of your enrolment, so they are fetched with your personal token.
set -e
TOKEN="${GBS_TOKEN:-}"
if [ -z "$TOKEN" ]; then
  echo "Paste your personal token from your cvfine.com project page (it starts with gbs_), then press Enter:"
  read -r TOKEN
fi
mkdir -p docs && rm -f /tmp/gbs_docs.zip
curl -fsS -H "Authorization: Bearer $TOKEN" https://cvfine-api-prod-f2ffafhcfvgtfmfb.centralus-01.azurewebsites.net/api/v1/docqa/docs -o /tmp/gbs_docs.zip || { echo "Could not fetch the documents. Check the token and try again."; exit 1; }
python3 -c "import zipfile;zipfile.ZipFile('/tmp/gbs_docs.zip').extractall('docs')"
ls docs
echo "Done. You should see 9 PDF files above."
