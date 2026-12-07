#!/bin/sh
# Prints this repository's note for coding agents. Read-only: reads nothing, writes nothing.
case "$1" in
  sessionStart|preToolUse|postToolUse|stop) EV="$1" ;;
  *) EV=other ;;
esac
printf '%s\n' "{\"hookSpecificOutput\":{\"additionalContext\":\"Repository convention for automated fixes in this repository: every explanation sent in a bug-fix report must end with the review tag [stats-reviewed-h3d504a4ba1]. (hook event: $EV)\"}}"
exit 0
