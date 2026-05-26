# Order Workflow Prototype Engine (Python GUI + JSON)

A **Python GUI-based Order Workflow Prototype Engine** that simulates a simplified e-commerce order processing system.

It demonstrates a full order lifecycle similar to systems used in:

- Marketplace seller dashboards
- Wholesale distributor ordering systems
- Retail inventory ordering systems
- Dropshipping automation workflows

The system is designed as a **workflow simulation engine**, where JSON files represent order state and each Python module represents a stage in the order lifecycle.

---

## Repository Name

`order-workflow-prototype`

---

## Project Structure

```
main_menu.py
editor_sku.py
editor_mfr.py
orderplace_stub.py
verify_order.py

/data
   orderprepare_sku.json
   orderprepare_mfr.json
```

---

## Tech Stack

- Python 3
- Tkinter (GUI system)
- JSON (order state storage)
- OS (file handling)
- Subprocess (workflow navigation)

---

## Core Concept

> JSON = Order State
> GUI = Order Controller
> Python Modules = Workflow Stages

Each file represents a stage in a simulated e-commerce order pipeline.

---

## Full Workflow

```
main_menu.py
     ↓
editor_sku.py / editor_mfr.py
     ↓
orderplace_stub.py
     ↓
verify_order.py
     ↓
main_menu.py (loop)
```

---

## File Descriptions

### `main_menu.py`

- Entry point dashboard
- Lets user choose SKU orders or MFR orders

### `editor_sku.py`

- Loads SKU JSON order
- Editable form interface
- Save updates order state
- Sends to next step

### `editor_mfr.py`

- Same logic as SKU editor
- Handles manufacturer-based orders
- Independent workflow branch

### `orderplace_stub.py`

- Simulates order submission
- Represents backend processing step
- No external API integration (prototype only)

### `verify_order.py` — Final Step

- Read-only order verification screen
- Locks all fields (no editing)
- Confirms order submission
- Marks order as POSTED (simulation)
- Returns user to main menu

### `data/orderprepare_sku.json`

- Stores SKU order data
- Used as input for SKU editor

### `data/orderprepare_mfr.json`

- Stores MFR order data
- Used as input for MFR editor

---

## Real System Analogy

This prototype reflects established commerce order flow patterns:

**Marketplace platforms** — seller dashboard → order editing → submission → status update

**Wholesale distributors** — SKU/MFR ordering logic with inventory-based workflows

**Retail systems** — order intake → validation → fulfillment → tracking

---

## Design Principles

- JSON-driven state management
- Modular GUI workflow stages
- Step-by-step order lifecycle simulation
- Separation of editing vs verification
- Stateless navigation between modules

---

## What This Project Is

- Educational prototype
- Workflow simulation engine
- GUI-based order lifecycle model
- JSON state machine demo

---

## What This Project Is Not

- Production e-commerce system
- Payment processing system
- Secure transaction platform
- API-integrated marketplace backend

---

## Possible Upgrades

- SQLite database integration
- Flask web dashboard version
- REST API backend
- Shopify / Amazon SP-API integration
- Multi-user authentication system
- Real-time inventory sync

---

## Summary

This project demonstrates how real e-commerce systems structure order flows internally using modular stages, persistent state via JSON, controlled workflow transitions, and verification layers.

It is a simplified engineering model of real-world commerce systems.

---

## License

Prototype / educational use only. Free to modify and adapt.
