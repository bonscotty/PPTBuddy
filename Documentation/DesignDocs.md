PPT BUDDY

Purpose
A script to generate PPTX files from CSV data using a template.
Designed to be run from a scheduler/AWS lambda etc.

How it works
1. Script will validate the following
    a. existence of template
    b. existence of data
2. Script will identify and categorise tables, charts (including type) and print out a list
3. Script will scan CSV files and identify table headers
4. User will input the header/section configuration
5. PPTX will be generated 
    a. optionally, it will be emailed to respective users

Structure
Data -> Where CSV files go into
Documentation -> Self explanatory
Template -> Where PPTX template files are stored