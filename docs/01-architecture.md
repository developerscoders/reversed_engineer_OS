# Architecture

1. Platform/firmware: manufacturer, model, SKU, BIOS and baseboard strings via CIM/SMBIOS.
2. CPU: vendor, brand, family/model/stepping, feature bits and Windows topology records.
3. Memory: installed/available memory and firmware-reported DIMM descriptors.
4. Storage/I/O: disks, partitions, volumes and Plug-and-Play identifiers.
5. Runtime: processes, parent PIDs, thread counts and resource samples.
6. Analysis: process tree, summaries and timestamped JSON evidence.

Firmware strings are not independent proof of physical board identity. PnP parent IDs show Windows device relationships, not a complete electrical schematic. Unavailable temperature, RAM channel mode or PCIe link width is not guessed.
