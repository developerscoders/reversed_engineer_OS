# Investigation methodology

Start with non-elevated read-only collection. Compare identity with BIOS setup and vendor documentation; compare PnP inventory with Device Manager; validate CPU topology against processor documentation. Collect idle and controlled-workload baselines. Preserve raw reports.

## Future work
ETW traces for context switches, CPU sampling, thread ready time and scheduling latency; supported ACPI/vendor sensor interfaces; PnP parent-child graph; historical samples. Physical schematics require manufacturer documentation or lab inspection.
