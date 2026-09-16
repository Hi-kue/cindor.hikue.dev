#!/usr/bin/env python

import json
import os
import re
import urllib.parse
from pathlib import Path

import click
import yaml

# README
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
# This script is a tool for people who aren't using
# obsidian to edit, create, or manage cindor vault.
# If you don't like obsidian, or don't intend to use
# obsidian in your daily workflow; Consider running
# this script instead.
#
# What does this script do?
#
# This script is designed to be able to do the
# following tasks:
#
# - Create new vault files and subfolder structures if
#   they don't already exist.
# 		- This includes using fuzzy search for existing
# 		  files, and creating new ones using templates
#         found in `tmpl`.
# - Create new vault folders if they don't already exist.
# - Modify existing vault files.
# - Open existing vault files in your default editor of
#   choice.
#
# NOTE: YOU MUST HAVE UV INSTALLED AND PROPERLY CONFIGURED
# TO BE ABLE TO RUN THIS SCRIPT SUCCESSFULLY. IF YOU DON'T
# HAVE UV INSTALLED, PLEASE REFER TO THE OFFICIAL UV GUIDE
# FOR FURTHER INSTRUCTIONS OR USE YOUR OWN PACKAGE MANAGER:
#
# https://docs.astral.sh/uv/getting-started/installation/
#
# Current File: vaultools.py
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*

if __name__ == "__main__":
	pass
