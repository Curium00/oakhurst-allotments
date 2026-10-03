#!/bin/sh
# Nightly copy of the database to the village hall server.
scp -i deploy/hall-backup.pem data/oakhurst.db backup@hall.oakhurst.example:/srv/backups/
