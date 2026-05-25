# hiturls


hiturls is a CLI that hits all urls in a file and populates it in your burpsuite/caido instance. Instead of going through them manually to populate it in your burpsuite or caido instance, this script will automatically do it for you. You can perform GET or POST requests against the urls.


# Setup

The only setup that is needed is changing the hardcoded proxy port to your burpsuite/caido port so that the requests intercept!

# Usage

## GET
python3 hiturls.py -f urls.md

## POST
python3 hiturls.py -f urls.md --post

