# Invalid Conclusions - Anti-Pattern Reference

## Overview

This document lists common invalid conclusions that V2 status reports must never produce. Each entry shows the incorrect reasoning, the corrected conclusion, and the reasoning.

## 1. File Exists vs Feature Complete

### Invalid

File exists, therefore the feature is complete.

### Allowed

Frontend implementation exists, but browser interaction was not verified.

### Reasoning

File existence proves only that code was written. It does not prove the feature runs, produces correct output, or handles edge cases.

## 2. Historical Output vs Current Version

### Invalid

Historical output files exist, therefore the current version works.

### Allowed

Historical execution evidence exists, but the current workspace version was not verified.

### Reasoning

Historical artifacts may reflect a different code state. Uncommitted changes or different dependencies can break behavior.

## 3. HTTP 200 vs Business Flow

### Invalid

HTTP 200 was returned, therefore the business flow succeeded.

### Allowed

The HTTP request succeeded; downstream processing and final business outcome were not verified.

### Reasoning

HTTP 200 only confirms the transport layer. The server may accept the request but fail during processing, storage, or response synthesis.

## 4. HTML/Static File vs Frontend Usability

### Invalid

A frontend file exists, therefore the frontend is completed and usable.

### Allowed

Frontend implementation exists, but browser interaction was not verified.

### Reasoning

Static markup does not guarantee runtime behavior: API integration, state management, error handling, and browser compatibility all require runtime verification.

## 5. CSV Generated vs Data Correctness

### Invalid

A CSV was generated, therefore generated data is correct.

### Allowed

The data file was generated; field integrity and business-rule correctness were not verified.

### Reasoning

File generation proves the pipeline ran, not that the output meets correctness requirements. Data may have duplicate keys, missing fields, incorrect relationships, or wrong values.

## 6. Code Matches Docs vs Rule Correctness

### Invalid

Code appears consistent with documentation, therefore the rule is correct.

### Allowed

Static consistency was observed; business correctness requires example-based verification.

### Reasoning

Consistency between code and docs only proves they describe the same thing. Both could be wrong together, or the rule may have edge cases not covered in either.

## 7. Dependencies Listed vs Project Runnable

### Invalid

Dependencies are listed, therefore the project can start.

### Allowed

Dependency declarations exist; startup was not executed in this pass.

### Reasoning

A dependency file lists requirements, but does not prove they are installed, compatible, or configured correctly.

## 8. No Tests Run vs No Test Failures

### Invalid

No test failures were found because no tests were run.

### Allowed

No test result is available because tests were not run during this pass.

### Reasoning

"Not tested" is not equivalent to "no bugs." The absence of a failure signal when no signal was generated is meaningless.
