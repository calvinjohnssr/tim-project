#!/bin/bash
exec 9>/tmp/d3-s3-sync.lock
flock -n 9 || exit 0
B=s3://tim-project-d3-results-061976161675/d3
D=/home/hatch/workspace/tim-project/d3
aws s3 sync "$D/results" "$B/results" --quiet
aws s3 sync "$D/checkpoints" "$B/checkpoints" --quiet
aws s3 cp "$D/run-record.md" "$B/run-record.md" --quiet
aws s3 cp "$D/status-record.json" "$B/status-record.json" --quiet
echo "$(date -u +%FT%TZ) sync ok" >> /home/ubuntu/d3-s3-sync.log
