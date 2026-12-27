# Bulk file download and bulk API call examples in Python

Short, working Python scripts for two everyday jobs: **downloading many files at once** and **sending many API calls at once**. Each script starts a tool on [Apify](https://apify.com), waits for it and saves the result, so the heavy work doesn't run on your computer.

The scripts are free (MIT license). The two tools they use are made by us, RJ DataTools, and are paid per result. Prices are [below](#-what-it-costs).

## 📚 The examples

| I want to | Script |
| --- | --- |
| 🗜️ Download a list of links into one ZIP | [`links_to_zip.py`](download-files/links_to_zip.py) |
| 🛍️ Download product images from a CSV, Excel file or Google Sheet, with a folder for each SKU | [`csv_images_by_sku.py`](download-files/csv_images_by_sku.py) |
| 📕 Download all PDFs linked on a web page | [`pdfs_from_page.py`](download-files/pdfs_from_page.py) |
| 📊 Export every page of an API to CSV | [`all_pages_to_csv.py`](call-apis/all_pages_to_csv.py) |
| 🔁 Send one API call for each row of data | [`one_call_per_row.py`](call-apis/one_call_per_row.py) |
| 💻 Run a curl command in the cloud | [`run_curl.py`](call-apis/run_curl.py) |
| 📋 Run many curl commands in one go | [`many_curl_commands.py`](call-apis/many_curl_commands.py) |

## 🚀 Start in three steps

1. Copy your token from [Apify's settings](https://console.apify.com/settings/integrations). Any Apify account works.
2. Download this repository and set the token:

   ```bash
   pip install -r requirements.txt
   export APIFY_TOKEN=your_token        # Windows PowerShell: $env:APIFY_TOKEN="your_token"
   ```

3. Run a script:

   ```bash
   python download-files/links_to_zip.py
   ```

   ```text
   failed https://raw.githubusercontent.com/github/explore/main/no-such-file.png The site answered with error 404
   saved dummy.pdf
   saved python.png
   Wrote files_1.zip
   ```

   One of the sample links is broken on purpose, to show how failed links are reported.

Each script has sample data, so it works before you change anything. [`run_tool.py`](run_tool.py) does the talking to Apify and limits every run to $0.25 unless you change `max_usd`.

## 📥 Download files in bulk

[![Bulk File Downloader](images/bulk-file-downloader.jpg)](https://apify.com/rj-datatools/bulk-file-downloader)

Change the settings in the script to fit your job:

```python
rows = run_tool("rj-datatools/bulk-file-downloader", {
    "spreadsheet": "https://example.com/products.xlsx",
    "fileNameField": "SKU",   # name the files after this column
    "folderField": "SKU",     # one folder for each SKU
    "onlyNew": True,          # skip what an earlier run saved
    "zip": True,
})
```

It reads links, web pages, CSV, Excel, Google Sheets and Apify datasets. It can't open files behind a login or files that only appear after JavaScript runs. [All settings](https://apify.com/rj-datatools/bulk-file-downloader/input-schema)

## 🔁 Send API calls in bulk

[![cURL and HTTP Request Runner](images/api-request-runner.jpg)](https://apify.com/rj-datatools/api-request-runner)

Tell it how your API splits long lists:

| Your API | `paging` | `pagingField` |
| --- | --- | --- |
| Sends a `Link` header, like GitHub, WordPress and Shopify | `header` | not needed |
| Has the next link in the answer | `field` | where it is, such as `paging.next` |
| Has a code for the next page | `code` | such as `cursor=meta.next_cursor` |
| Uses page numbers | `page` | the name in the link, such as `page` |
| Uses an offset | `offset` | the name in the link, such as `skip` |

Put API keys in `secretHeaders`, never in the link. [All settings](https://apify.com/rj-datatools/api-request-runner/input-schema)

## 💰 What it costs

| Tool | Price | Free |
| --- | --- | --- |
| [Bulk File Downloader](https://apify.com/rj-datatools/bulk-file-downloader) | $1 per 1,000 files of up to 5 MB | Links that fail |
| [cURL and HTTP Request Runner](https://apify.com/rj-datatools/api-request-runner) | $1 per 1,000 answered requests | Requests that get no answer |

Starting a run costs a small fraction of a cent, and each further 5 MB of a file costs $0.003. The tool pages always have the current price.

## 🐛 Something not working?

Use the **Issues** tab on the page of the tool, and include the settings you used. Leave out keys and private links.
