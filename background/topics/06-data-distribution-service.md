# Data Distribution Service — DDS (`[33, 56]`)

Standalone guide to the **OMG Data Distribution Service (DDS)** specification (Version 1.4, `formal/2015-04-10`, April 2015, and the OMG DDS portal; cited by Privadome as `[33]` and `[56]` on p. 38, together with DDS Security 1.1, `formal/18-04-01`).
Related repo notes: [`07-ros2.md`](07-ros2.md), [`08-sros.md`](08-sros.md), [`../09-ros2-and-sros.md`](../09-ros2-and-sros.md).
Slides: [11 PD-ROS](../../slides/pages/11-pdros.md), [6 STRIDE](../../slides/pages/06-stride.md).

## 1. Overview and motivation

Distributed real-time systems—such as air-traffic control, autonomous vehicles, industrial automation, and delivery drones—comprise dozens of independent software modules (camera drivers, GPS parsers, flight planners, obstacle detectors, telemetry loggers) that must exchange high-rate sensor streams reliably and with bounded latency.
Traditional point-to-point client–server sockets tightly couple every sender to every receiver's IP address and port, while centralized message brokers create both a performance bottleneck and a single point of failure (the very weakness that limited ROS 1's central `roscore` master).

The **Object Management Group (OMG) Data Distribution Service (DDS)** (`omg2015dds`, `[33, 56]`) is an open, vendor-neutral middleware standard designed specifically for **Data-Centric Publish–Subscribe (DCPS)** communication in real-time distributed systems.
Instead of passing opaque byte streams through a central server, DDS exposes a virtual **Global Data Space**: publishers declare what typed data they produce, subscribers declare what data they want and with what timing or reliability guarantees, and the middleware handles peer-to-peer discovery, serialization, filtering, multicast transport, and—via **DDS Security** (`omg2018ddssecurity`)—data-centric cryptographic access control.

## 2. How it works

### The Data-Centric Publish–Subscribe (DCPS) model

DDS v1.4 (`omg2015dds`, §§1–2.2, spec pp. 1–12) organizes communication around five core entities living inside a logical **Domain** (identified by an integer `domain_id`, isolating unrelated applications sharing a physical network):

```mermaid
flowchart LR
  subgraph Domain["DDS Global Data Space (Domain ID, e.g., 0)"]
    T["Topic\n(Name + Strongly-Typed Schema + Optional Key)"]
  end
  DP1["DomainParticipant A"] --> Pub["Publisher"] --> DW["DataWriter\n(Offered QoS)"]
  DW -- "write(sample)" --> T
  T -- "RTPS wire protocol\n(UDP/multicast/SHM)" --> DR["DataReader\n(Requested QoS)"]
  DR --> Sub["Subscriber"] --> DP2["DomainParticipant B"]
```

1. **`DomainParticipant`.** An application's entry point into a DDS domain and factory for all other entities (in ROS 2, a process or context creates a participant hosting one or more nodes).
2. **`Topic`.** Uniquely names a stream of strongly typed data structures within the domain (e.g., an image frame or GPS fix). Because the middleware knows the data type (defined in OMG IDL), DDS can serialize payloads cross-platform, enforce type safety, distinguish multiple keyed **instances** within one topic (e.g., telemetry keyed by `drone_id`), and even support SQL-like **content-filtered topics** (`omg2015dds`, §2.2.1, spec pp. 8–9).
3. **`Publisher` and `DataWriter`.** A `Publisher` groups one or more typed `DataWriter` objects; calling `write()` on a `DataWriter` injects a new data sample into the Global Data Space.
4. **`Subscriber` and `DataReader`.** A `Subscriber` groups `DataReader` objects that receive matching samples either asynchronously via event **Listeners** (callbacks) or synchronously via **WaitSets** and **Conditions** (`omg2015dds`, spec p. 9).

### Decentralized discovery and the RTPS wire protocol

DDS applications never configure peer IP addresses manually and do not rely on a central broker.
Interoperability across different vendor implementations (such as eProsima Fast DDS, Eclipse Cyclone DDS, or RTI Connext) is standardized by a companion OMG specification, the **Real-Time Publish–Subscribe (DDSI-RTPS)** wire protocol (`omg2015dds`, spec p. 2).
When a `DomainParticipant` joins a domain, RTPS runs automatic peer-to-peer **Simple Participant Discovery** and **Simple Endpoint Discovery** (using UDP multicast or configured peers), exchanging metadata over standardized **built-in topics** (for participants, topics, publications, and subscriptions).
Whenever a `DataWriter` and `DataReader` share the same domain, topic name, compatible data type, and compatible Quality of Service policies, the middleware automatically establishes a direct communication path (UDP unicast, UDP multicast, or local shared memory).

### Fine-grained Quality of Service (QoS) and RxO matching

A defining strength of DDS 1.4 is its rich catalog of over 20 declarative **QoS policies** (`omg2015dds`, §2.2.3, spec pp. 90–102) governing how data moves over unreliable or real-time networks:

- **`RELIABILITY`** (`BEST_EFFORT` vs. `RELIABLE`): lets high-rate camera frames drop stale packets instead of stalling, while guaranteeing ordered retransmission for control commands.
- **`DURABILITY`** (`VOLATILE`, `TRANSIENT_LOCAL`, `TRANSIENT`, `PERSISTENT`): determines whether late-joining subscribers receive historical samples (such as maps or configuration) or only live samples written after they join.
- **`HISTORY`** (`KEEP_LAST(depth)` vs. `KEEP_ALL`) and **`RESOURCE_LIMITS`**: bound memory queues when consumers lag behind sensors.
- **`DEADLINE`**, **`LIVELINESS`**, and **`LIFESPAN`**: detect stalled sensors, enforce update intervals, and expire stale data automatically.

Compatibility follows the **Request versus Offered (`RxO`)** contract (`omg2015dds`, spec p. 92): a `DataWriter` declares what quality it *offers* and a `DataReader` declares what it *requests*.
If a reader requests `RELIABLE` delivery while the writer only offers `BEST_EFFORT`, DDS refuses to match them and raises `OFFERED_INCOMPATIBLE_QOS` / `REQUESTED_INCOMPATIBLE_QOS` notifications.

### DDS Security (Version 1.1)

Standard DDS 1.4 transmits payloads and discovery traffic in the clear.
To secure distributed publish–subscribe without breaking peer-to-peer multicast (which point-to-point TLS tunnels disrupt), OMG standardized **DDS Security 1.1** (`formal/18-04-01`, `omg2018ddssecurity`), which embeds security directly into the RTPS wire protocol through a modular **Service Plugin Interface (SPI)** architecture:

1. **Authentication plugin:** performs mutual PKI authentication between `DomainParticipants` using X.509 certificates signed by an Identity CA and derives shared session secrets.
2. **Access Control plugin:** enforces signed XML **Governance** (domain-wide encryption/signing rules) and **Permissions** (per-participant topic publish/subscribe allow/deny lists) signed by a Permissions CA.
3. **Cryptographic plugin:** encrypts and authenticates RTPS messages, submessages, and serialized data payloads (using AES-GCM / AES-GMAC) at the granularity of individual topics.
4. **Logging plugin:** records security-relevant events (authentication failures, unauthorized topic access attempts) to a secure audit stream.
5. **Data Tagging plugin:** attaches security classification labels to data samples.

## 3. Role in Privadome

Privadome cites OMG DDS `[33, 56]` in **§4.1 (p. 38)** when introducing **ROS 2** as the software middleware running on commercial delivery drones: *"ROS2 uses the Data Distribution Service [33, 56] to match pairs of applications that have such a publish/subscribe relationship."*

DDS sits immediately underneath Privadome's **PD-ROS** architecture in three crucial ways:

1. **Topic transport for the camera pipeline.** On the drone's companion computer, the camera driver (`cam2image`), the sanitizer front end (`Sanitizer-FE` / `dummy`), and downstream apps (`showimage`, navigation) exchange `sensor_msgs/msg/Image` frames as DDS topics (in ROS 2, mapped onto DDS topic names prefixed with `rt/`, e.g., `rt/image` or `rt/dummy`, as visible in `PrivaDome-master/PD-ROS/sros2_demo/`).
2. **Enforcement engine behind SROS2 manifests.** When Privadome states that PD-ROS relies on SROS application manifests to prevent any application other than `Sanitizer-FE` from subscribing to `VideoFeed` (pp. 37–38), the component that actually checks certificates, validates signed `permissions.xml` / `governance.xml` files, encrypts payloads, and rejects unauthorized subscriptions is the **DDS Security 1.1 Access Control, Authentication, and Cryptographic plugins** inside the ROS 2 DDS vendor layer!
3. **Shared-memory and socket reality.** Because DDS implementations run inside each ROS 2 application's userspace process and communicate over OS sockets or shared memory, DDS Security enforces *topic-level cryptographic access control*, **not** OS-level process sandboxing.

## 4. Limitations and nuances

- **Middleware boundary vs. OS boundary (Privadome factor F2).** DDS Security only governs traffic that passes through the DDS layer. A malicious drone application can ignore DDS entirely and communicate with a colluding process via raw Linux sockets, UNIX domain sockets, pipes, files, or shared memory—precisely Privadome's residual risk **F2** (p. 39, Appendix A3 p. 48) and the central critique of Privaros `[16]`.
- **Identity belongs to a DDS participant, not to a binary.** The plugins check the X.509 certificate of a `DomainParticipant` (e.g., `CN=/image_tools/dummy` in `privadome2022code`), not a hash of the running program: see the [SROS guide](08-sros.md), §3, and erratum E6.
- **Performance and discovery overhead.** DDS Security adds a certificate handshake at node start and encryption on every message. Neither paper isolates this cost: Privaros's `+5.9%` to `+34.5%` latency is measured against a baseline that already has SROS enabled (`beck2020privaros`, §5.2), and Privadome attributes the slower launch (`4.78 s → 10.66 s`) to attestation and to storing manifests (p. 40).

## 5. References

`omg2015dds`, `omg2018ddssecurity`, `ros2-docs`, `ros2-security-docs`, `white2018ppac`, `beck2020privaros`, `pillai2024privadome`, `privadome2022code`.
