# GridPulse — Energy Usage Analysis

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Derives energy consumption from cumulative meter readings and estimates interval cost.

## Quick start
Python 3.11+; standard library only.

```bash
python energy_usage.py 20 91 --rate 8
python -m unittest discover -s tests
```

## Limitations
Local calculation; dashboard, meter reset recovery and forecasting are not included.

All examples are synthetic.
