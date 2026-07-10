# Verification Contracts

## Overview

A verification contract defines the minimum verification required before a feature can be claimed as working. These contracts prevent false conclusions from insufficient evidence.

## 1. Frontend Features

### Minimum Verification Items

1. Page actually opens.
2. Core buttons are operable.
3. API requests succeed.
4. Success state renders correctly.
5. Error state renders correctly.
6. No critical errors in browser console.

### Allowed Conclusion Without Browser Verification

IMPLEMENTED + V1
Frontend static implementation exists; browser interaction was not verified.

## 2. API Features

### Minimum Verification Items

1. Actual request is sent.
2. Status code is verified.
3. Response structure is verified.
4. Business result is verified.
5. Error input is verified.
6. Key side effects are verified.

### Allowed Conclusion Without Runtime Verification

IMPLEMENTED + V1
Endpoint implementation exists statically; runtime request behavior was not verified.

## 3. Data Generation Modules

### Minimum Verification Items

1. Output file or object is successfully generated.
2. Count matches configuration.
3. No duplicate unique keys.
4. Foreign key relationships are correct.
5. Required fields are complete.
6. Time order is correct.
7. Boundary inputs are validated.
8. Output data complies with business rules.

### Allowed Conclusion Without Data Validation

IMPLEMENTED + V1
Data file was generated; field integrity and business-rule correctness were not verified.

## 4. Rule Engines

### Minimum Verification Items

1. Manually confirmed golden inputs are used.
2. Expected results are predefined by a person.
3. Actual output is compared against expectations.
4. Normal scenarios are covered.
5. Edge scenarios are covered.
6. Conflict scenarios are covered.
7. Anomaly scenarios are covered.

### Allowed Conclusion Without Example Verification

IMPLEMENTED + V2
Rule engine exists with historical output; business correctness requires example-based verification.

## 5. Async Send Chains

### Minimum Verification Layers

Each layer must be recorded separately:

HTTP send
Server receive
Business processing
Downstream consumption
Final storage
Result correctness

### Allowed Conclusion for Partial Evidence

HTTP 200 only proves transport layer.
Business chain is NOT proven.

## 6. Configuration and Deployment

### Minimum Verification Items

1. Config file exists.
2. Config is parseable.
3. Required parameters exist.
4. Service can start.
5. Health check passes.
6. Actual access succeeds.

### Allowed Conclusion Without Startup

Config declarations exist; startup was not executed during this pass.
