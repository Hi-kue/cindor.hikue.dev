#!/usr/bin/env bash

# README
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
# This script is responsible for deploying the documentation
# site (Cindor) on Cloudflare Pages. When its executed, it
# will run the following command:
#
# npx wrangler pages deploy --project-name=cindor-docs --commit-dirty=true
#
# NOTE: YOU MUST HAVE WRANGLER INSTALLED AND PROPERLY CONFIGURED
# TO BE ABLE TO RUN THIS SCRIPT SUCCESSFULLY. IF YOU DON'T
# HAVE WRANGLER INSTALLED, PLEASE REFER TO THE OFFICIAL GUIDE
# FOR FURTHER INSTRUCTIONS:
#
# https://developers.cloudflare.com/workers/wrangler/install-and-update/
#
# Current File: deploy.sh
# Commands: N/A
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../scripts" && pwd)"
source "$SCRIPT_DIR/logs.sh"

set -euo pipefail

npx wrangler pages deploy --project-name=cindor-docs --commit-dirty=true