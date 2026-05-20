# Slack Notify

Posts a message to a Slack channel via `chat.postMessage`.

## Variables

| Name             | Type   | Secret | Notes                                              |
|------------------|--------|--------|----------------------------------------------------|
| SLACK_BOT_TOKEN  | string | yes    | Bind to Office Secret `SLACK_BOT_TOKEN`.           |
| CHANNEL          | string | no     | Channel ID or name. Default `#general`.            |
| MESSAGE          | string | no     | Message body. Slack mrkdwn supported.              |

## Slack setup

1. Create a Slack app at api.slack.com/apps and add the
   `chat:write` bot scope.
2. Install the app to your workspace, copy the Bot User OAuth
   token (starts with `xoxb-`).
3. Add it as the Office Secret `SLACK_BOT_TOKEN` under
   Settings → Security → Office Secrets.
4. On this script's Variables page, bind `SLACK_BOT_TOKEN` to
   the Office Secret you just added.
