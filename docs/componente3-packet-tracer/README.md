# Componente 3 – VLAN en Cisco Packet Tracer

Red de origen (centro de datos) del caso SIGEC segmentada con VLAN IEEE 802.1Q, con enrutamiento entre VLAN (router-on-a-stick), ACL y NAT estático para resolver el solapamiento con la red en Azure.

**Archivo:** `cristhianherrera_SP2_Componente3.pkt` (Cisco Packet Tracer 9.0.1)

## Topología
- **R-BORDE** (2911): Gi0/1 troncal a SW-CORE con subinterfaces; Gi0/0 enlace VPN simulado a Azure (192.0.2.0/30).
- **SW-CORE** y **SW-ACCESO** (2960): unidos por troncal 802.1Q (VLAN nativa 99).
- **R-AZURE** (2911) + **SW-AZURE**: simulan la red virtual en la nube; NAT 10.10.20.50 → 10.200.20.50.

## Plan de VLAN y direccionamiento
| VLAN | Nombre | Subred | Gateway | Equipos |
|---|---|---|---|---|
| 10 | APLICACIONES | 10.10.10.0/24 | 10.10.10.1 | SRV-APP .10, SRV-APP2 .11 |
| 20 | BASES_DATOS | 10.10.20.0/24 | 10.10.20.1 | SRV-BD .10 |
| 30 | USUARIOS | 10.10.30.0/24 | 10.10.30.1 | PC-FISCAL1 .11, PC-FISCAL2 .12 |
| 40 | REPLICACION | 10.10.40.0/24 | 10.10.40.1 | SRV-REPLICA .10 |
| 99 | GESTION (nativa) | 10.10.99.0/24 | 10.10.99.1 | SW-CORE .2, SW-ACCESO .3 |
| — | Azure (solapada) | 10.10.20.0/24 | 10.10.20.1 | AZ-SQL .50 (publicada como 10.200.20.50) |

## Configuraciones clave
```
! R-BORDE
interface GigabitEthernet0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ip access-group USUARIOS-SIN-BD in
ip access-list extended USUARIOS-SIN-BD
 deny ip 10.10.30.0 0.0.0.255 10.10.20.0 0.0.0.255
 permit ip any any
ip route 10.200.20.0 255.255.255.0 192.0.2.2

! SW-CORE (troncal)
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,40,99

! R-AZURE (NAT por solapamiento)
ip nat inside source static 10.10.20.50 10.200.20.50
```

## Pruebas
| Prueba | Resultado |
|---|---|
| SRV-APP2 → SRV-APP (misma VLAN, por troncal) | OK, TTL 128 |
| PC-FISCAL1 → SRV-APP (entre VLAN) | OK, TTL 127 |
| PC-FISCAL1 → SRV-BD con ACL | Bloqueado |
| SRV-REPLICA → 10.10.20.50 (solapada) | Falla |
| SRV-REPLICA → 10.200.20.50 (NAT) | OK, TTL 126 |

Informe completo: `cristhianherrera_SP2_Componente3.pdf`.
