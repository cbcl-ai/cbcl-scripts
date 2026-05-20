# Web Summariser

Fetches a URL, sends the body to OpenAI Chat, notifies the Manager
with a one-paragraph summary.

## Variables

| Name           | Type   | Secret | Notes                                                 |
|----------------|--------|--------|-------------------------------------------------------|
| URL            | string | no     | Required. Public HTTP(S) URL.                         |
| OPENAI_API_KEY | string | yes    | Bind to Office Secret `OPENAI_API_KEY` in Variables.  |
| MODEL          | string | no     | OpenAI chat model (default `gpt-4o-mini`).            |

## Office Secret binding

This script needs an OpenAI API key. The manifest declares
`OPENAI_API_KEY` as `is_secret: true`; in the Variables UI on the
script's detail page, toggle the row to "Office Secret" and pick
`OPENAI_API_KEY` (add it under Settings → Security → Office
Secrets if it doesn't exist yet).
