# Unified Logging System

## Overview
This project implements a centralized logging system using Python and Flask.

## Features
- Unified log schema
- Centralized logging
- REST API endpoint
- JSON log storage
- Error handling

## Technologies Used
- Python
- Flask
- JSON
- Postman

## API Endpoint
POST /log

## Sample JSON
{
  "module": "evaluation",
  "event": "score_generated",
  "data": {
    "score": 95
  }
}