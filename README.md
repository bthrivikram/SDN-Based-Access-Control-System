# 📘 SDN-Based Access Control using POX

## 🔹 Problem Statement
Traditional networks rely on distributed decision-making where each switch independently forwards packets. This makes enforcing centralized access control policies difficult and inefficient.

This project implements a Software Defined Networking (SDN)-based access control system using the POX Controller and Mininet.  
The controller dynamically decides which hosts are allowed to communicate.

### 🎯 Objective
- Automatically whitelist first two hosts
- Allow communication only between whitelisted hosts
- Block all other hosts
- Use OpenFlow match-action rules to enforce decisions

---

## 🔹 Controller Logic (Summary)
- Broadcast (ARP, etc.) → always allowed  
- First two hosts → added to whitelist  
- Whitelisted hosts → ALLOW (FLOOD)  
- Others → BLOCK (DROP)

---

## 🔹 Setup Steps

### 1️⃣ Install Required Tools
```bash
sudo apt update
sudo apt install mininet openvswitch-switch git python3
```

---

### 2️⃣ Clone POX Controller
```bash
git clone https://github.com/noxrepo/pox.git
cd pox
```

---

### 3️⃣ Add Your Controller Code
```bash
nano access_control.py
```
Paste your controller code and save.

---

### 4️⃣ Start POX Controller
```bash
cd ~/pox
python3 pox.py log.level --DEBUG access_control
```

---

### 5️⃣ Run Mininet Topology
```bash
sudo mn --controller=remote,ip=127.0.0.1,port=6633 --switch=ovsk --topo=single,3
```

---

### 6️⃣ Test the Network

#### ✅ Allowed Communication
```bash
h1 ping h2
```

#### ❌ Blocked Communication
```bash
h3 ping h1
```

---

## 🔹 Expected Output

### ✔️ Controller Logs
- First two hosts added:
```
Added to whitelist: <MAC>
```

- Allowed traffic:
```
ALLOW: h1 -> h2
```

- Blocked traffic:
```
BLOCK: h3 -> h1
```

---

### ✔️ Ping Results

| Test | Result |
|------|--------|
| h1 → h2 | Success |
| h2 → h1 | Success |
| h3 → h1 | 100% Packet Loss |

---

### ✔️ Flow Behavior
- Whitelisted hosts → packets forwarded (FLOOD)
- Non-whitelisted hosts → packets dropped (NO ACTION)

---

## 🔹 Key Concept
This project demonstrates the power of SDN (centralized control):
- Policies are enforced at controller level
- Switches follow installed rules
- Easy to scale and modify access control

---

## 🔹 Tools Used
- POX Controller  
- Mininet  
- OpenFlow  
- Open vSwitch  
