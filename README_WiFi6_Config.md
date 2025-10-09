## Wi-Fi 6 Parameters for OMNeT++ Scenarios

This project adds Wi-Fi 6 (802.11ax) simulation parameters to `omnetpp_scenario2.ini` through `omnetpp_scenario5.ini`. These parameters enable key Wi-Fi 6 features:

- **enableOFDMA**: Toggle OFDMA support.
- **enableMUMIMO**: Toggle MU-MIMO support.
- **bssColor**: Set BSS color for spatial reuse.
- **enableTWT**: Toggle Target Wake Time.
- **axDataRates**: Configure Wi-Fi 6 data rates.

### How to Use

1. Open the desired scenario `.ini` file.
2. Add or modify the Wi-Fi 6 parameters under the relevant module or network section.
3. Run the simulation to test Wi-Fi 6 features.

See the main project README for parameter details and examples.
