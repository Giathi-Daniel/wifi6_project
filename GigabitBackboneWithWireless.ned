import inet.node.inet.StandardHost;
import inet.node.inet.WirelessHost;
import inet.node.ethernet.EthernetSwitch;
import inet.node.wireless.AccessPoint;
import inet.networklayer.configurator.ipv4.Ipv4NetworkConfigurator;
import inet.physicallayer.ieee80211.packetlevel.Ieee80211ScalarRadioMedium;
channel Eth10G extends ned.DatarateChannel {
    datarate = 10Gbps;
    delay = 0.0001s;
}
channel Eth1G extends ned.DatarateChannel {
    datarate = 1Gbps;
    delay = 0.0001s;
}
module Subnet
{
    parameters:
        int id;
        int clientsPerSubnet = default(20);
    submodules:
        edgeSwitch: EthernetSwitch {
            @display("p=200,200");
        }
        ap: AccessPoint {
            @display("p=200,150");
        }
        wiredHost[clientsPerSubnet]: StandardHost {
            @display("p=100,250+index*18");
        }
        wirelessHost[clientsPerSubnet]: WirelessHost {
            @display("p=300,250+index*18");
        }
    connections allowunconnected:
        for j=0..clientsPerSubnet-1 {
            wiredHost[j].ethg++ <--> Eth1G <--> edgeSwitch.ethg++;
        }
        edgeSwitch.ethg++ <--> Eth1G <--> ap.ethg++;
}
network GigabitBackboneWithWireless
{
    parameters:
        int numSubnets = default(5);
        int clientsPerSubnet = default(20);
    submodules:
        radioMedium: Ieee80211ScalarRadioMedium {
            @display("p=50,50");
        }
        configurator: Ipv4NetworkConfigurator {
            @display("p=50,100");
        }
        backbone: EthernetSwitch {
            @display("p=300,200");
        }
        videoServer: StandardHost {
            @display("p=300,100;i=server");
        }
        subnet[numSubnets]: Subnet {
            parameters:
                id = index;
                clientsPerSubnet = clientsPerSubnet;
        }
    connections allowunconnected:
        videoServer.ethg++ <--> Eth10G <--> backbone.ethg++;
        for i=0..numSubnets-1 {
            backbone.ethg++ <--> Eth10G <--> subnet[i].edgeSwitch.ethg++;
        }
}