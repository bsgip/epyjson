# e-JSON schema

**Title:** e-JSON schema

|                           |             |
| ------------------------- | ----------- |
| **Type**                  | `object`    |
| **Required**              | No          |
| **Additional properties** | Not allowed |

**Description:** JSON schema for the e-JSON data format that represents electrical networks

| Property                           | Pattern | Type             | Deprecated | Definition           | Title/Description |
| ---------------------------------- | ------- | ---------------- | ---------- | -------------------- | ----------------- |
| - [ejson_version](#ejson_version ) | No      | string           | No         | -                    | e-JSON Version    |
| - [id](#id )                       | No      | string           | No         | -                    | Network ID        |
| - [user_data](#user_data )         | No      | object           | No         | In #/$defs/user_data | User Data         |
| + [voltage_type](#voltage_type )   | No      | enum (of string) | No         | -                    | Voltage Type      |
| + [components](#components )       | No      | array            | No         | -                    | Component List    |

## <a name="ejson_version"></a>1. Property `e-JSON schema > ejson_version`

**Title:** e-JSON Version

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

**Description:** Version number in the form a.b.c. Versions start at 1.0; a increments at major breaking changes, b increments at minor breaking changes, and c increments for non-breaking changes

**Example:**

```json
"2.0.0"
```

| Restrictions                      |                                                                                                                                              |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[0-9]+\.[0-9]+\.[0-9]+$``` [Test](https://regex101.com/?regex=%5E%5B0-9%5D%2B%5C.%5B0-9%5D%2B%5C.%5B0-9%5D%2B%24&testString=%222.0.0%22) |

## <a name="id"></a>2. Property `e-JSON schema > id`

**Title:** Network ID

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

**Description:** Network ID

## <a name="user_data"></a>3. Property `e-JSON schema > user_data`

**Title:** User Data

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Any type allowed  |
| **Defined in**            | #/$defs/user_data |

**Description:** Non-e-json annotations

## <a name="voltage_type"></a>4. Property `e-JSON schema > voltage_type`

**Title:** Voltage Type

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | Yes                |

**Description:** Voltage type, ll (line to line equivalent) or lg (line to ground), for base and setpoint voltages. "ll" is to be precisely interpreted as just the line to ground voltage times sqrt(3).

**Examples:**

```json
"ll"
```

```json
"lg"
```

Must be one of:
* "ll"
* "lg"

## <a name="components"></a>5. Property `e-JSON schema > components`

**Title:** Component List

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | Yes     |

**Description:** List of all network components (nodes and elements)

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be       | Description |
| ------------------------------------- | ----------- |
| [e-JSON Component](#components_items) | -           |

### <a name="components_items"></a>5.1. e-JSON schema > components > e-JSON Component

**Title:** e-JSON Component

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `combining`       |
| **Required**              | No                |
| **Additional properties** | Any type allowed  |
| **Defined in**            | #/$defs/component |

| Property                          | Pattern | Type             | Deprecated | Definition | Title/Description |
| --------------------------------- | ------- | ---------------- | ---------- | ---------- | ----------------- |
| - [type](#components_items_type ) | No      | enum (of string) | No         | -          | -                 |

| All of(Requirement)                  |
| ------------------------------------ |
| [item 0](#components_items_allOf_i0) |
| [item 1](#components_items_allOf_i1) |
| [item 2](#components_items_allOf_i2) |
| [item 3](#components_items_allOf_i3) |
| [item 4](#components_items_allOf_i4) |
| [item 5](#components_items_allOf_i5) |
| [item 6](#components_items_allOf_i6) |

#### <a name="components_items_allOf_i0"></a>5.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 0`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_2"></a>5.1.1.1. If (type = "Node")

**Title:** Node Component

|                           |              |
| ------------------------- | ------------ |
| **Type**                  | `object`     |
| **Required**              | No           |
| **Additional properties** | Not allowed  |
| **Defined in**            | #/$defs/Node |

**Description:** A network node (bus). Its phs lists its conductors, including ground (G...) if anything connected to it is grounded

| Property                                                  | Pattern | Type            | Deprecated | Definition                       | Title/Description |
| --------------------------------------------------------- | ------- | --------------- | ---------- | -------------------------------- | ----------------- |
| + [id](#components_items_allOf_i0_then_id )               | No      | string          | No         | In #/$defs/component_id          | Component ID      |
| + [type](#components_items_allOf_i0_then_type )           | No      | const           | No         | In #/$defs/element_type          | Element Type      |
| + [phs](#components_items_allOf_i0_then_phs )             | No      | array of string | No         | In #/$defs/phs                   | Phases            |
| - [user_data](#components_items_allOf_i0_then_user_data ) | No      | object          | No         | Same as [user_data](#user_data ) | User Data         |
| - [v](#components_items_allOf_i0_then_v )                 | No      | array           | No         | In #/$defs/complex_array         | Node Voltage      |
| + [v_base](#components_items_allOf_i0_then_v_base )       | No      | number          | No         | In #/$defs/positive_number       | Node Base Voltage |
| - [lat_long](#components_items_allOf_i0_then_lat_long )   | No      | array of number | No         | In #/$defs/two_number_array      | Node Lat/Long     |
| - [xy](#components_items_allOf_i0_then_xy )               | No      | array of number | No         | In #/$defs/two_number_array      | Node Coordinates  |

###### <a name="components_items_allOf_i0_then_id"></a>5.1.1.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > id`

**Title:** Component ID

|                |                      |
| -------------- | -------------------- |
| **Type**       | `string`             |
| **Required**   | Yes                  |
| **Defined in** | #/$defs/component_id |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i0_then_type"></a>5.1.1.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > type`

**Title:** Element Type

|                |                      |
| -------------- | -------------------- |
| **Type**       | `const`              |
| **Required**   | Yes                  |
| **Defined in** | #/$defs/element_type |

**Description:** Element Type

###### <a name="components_items_allOf_i0_then_phs"></a>5.1.1.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > phs`

**Title:** Phases

|                |                   |
| -------------- | ----------------- |
| **Type**       | `array of string` |
| **Required**   | Yes               |
| **Defined in** | #/$defs/phs       |

**Description:** A list of phases. A phase is one of a node's conductors, labelled by a letter giving its role, optionally followed by a number distinguishing conductors with the same role: A, B and C (e.g. A, A1, A2) are phase conductors, with the nominal angles of phases A, B and C; N (e.g. N, N1) is a neutral; and G (e.g. G, G1) is ground. Ground is a single, ideal ground: every G label at every node is the same, common ground, and a number on a G label is electrically irrelevant and would not normally be used but could in principle carry extra semantic meaning. Each phase can only appear once.

**Examples:**

```json
[
    "A"
]
```

```json
[
    "A",
    "B",
    "C"
]
```

```json
[
    "A",
    "B",
    "C",
    "G"
]
```

```json
[
    "A1",
    "B1",
    "C1",
    "A2",
    "B2",
    "C2",
    "N"
]
```

**Examples:**

```json
[
    "A"
]
```

```json
[
    "A",
    "B",
    "C"
]
```

```json
[
    "A",
    "B",
    "C",
    "G"
]
```

```json
[
    "A1",
    "B1",
    "C1",
    "A2",
    "B2",
    "C2",
    "N"
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | N/A                |
| **Items unicity**    | True               |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                        | Description |
| ------------------------------------------------------ | ----------- |
| [phs items](#components_items_allOf_i0_then_phs_items) | -           |

###### <a name="components_items_allOf_i0_then_phs_items"></a>5.1.1.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > phs > phs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

| Restrictions                      |                                                                                         |
| --------------------------------- | --------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[ABCNG][0-9]*$``` [Test](https://regex101.com/?regex=%5E%5BABCNG%5D%5B0-9%5D%2A%24) |

###### <a name="components_items_allOf_i0_then_user_data"></a>5.1.1.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i0_then_v"></a>5.1.1.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v`

**Title:** Node Voltage

|                |                       |
| -------------- | --------------------- |
| **Type**       | `array`               |
| **Required**   | No                    |
| **Defined in** | #/$defs/complex_array |

**Description:** The current voltage in V of each phase, relative to ground: one value per entry of phs, including any ground (G...) labels (whose voltage is 0)

**Example:**

```json
[
    [
        1,
        2.3
    ],
    [
        2.0,
        0.0
    ],
    [
        0.0,
        -1.0
    ]
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                           | Description                                |
| --------------------------------------------------------- | ------------------------------------------ |
| [complex_number](#components_items_allOf_i0_then_v_items) | Complex number, stored as [<real>, <imag>] |

###### <a name="components_items_allOf_i0_then_v_items"></a>5.1.1.1.5.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > complex_number

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array of number`      |
| **Required**   | No                     |
| **Defined in** | #/$defs/complex_number |

**Description:** Complex number, stored as [<real>, <imag>]

**Example:**

```json
[
    4,
    7
]
```

**Example:**

```json
[
    4,
    7
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                | Description |
| -------------------------------------------------------------- | ----------- |
| [v items items](#components_items_allOf_i0_then_v_items_items) | -           |

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.1.1.5.1.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i0_then_v_base"></a>5.1.1.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v_base`

**Title:** Node Base Voltage

|                |                         |
| -------------- | ----------------------- |
| **Type**       | `number`                |
| **Required**   | Yes                     |
| **Defined in** | #/$defs/positive_number |

**Description:** The base voltage in V for the node, line to line or line to ground according to global voltage_type

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 0 |

###### <a name="components_items_allOf_i0_then_lat_long"></a>5.1.1.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > lat_long`

**Title:** Node Lat/Long

|                |                          |
| -------------- | ------------------------ |
| **Type**       | `array of number`        |
| **Required**   | No                       |
| **Defined in** | #/$defs/two_number_array |

**Description:** [latitude, longitude]

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                | Description |
| -------------------------------------------------------------- | ----------- |
| [v items items](#components_items_allOf_i0_then_v_items_items) | -           |

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.1.1.7.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i0_then_xy"></a>5.1.1.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > xy`

**Title:** Node Coordinates

|                |                          |
| -------------- | ------------------------ |
| **Type**       | `array of number`        |
| **Required**   | No                       |
| **Defined in** | #/$defs/two_number_array |

**Description:** Coordinates [x, y] e.g. for map datum

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                | Description |
| -------------------------------------------------------------- | ----------- |
| [v items items](#components_items_allOf_i0_then_v_items_items) | -           |

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.1.1.8.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

#### <a name="components_items_allOf_i1"></a>5.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 1`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_3"></a>5.1.2.1. If (type = "Infeeder")

**Title:** Infeeder Component

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Not allowed      |
| **Defined in**            | #/$defs/Infeeder |

**Description:** Network infeeder with constant voltage. It's wye connected: its connection lists its 2, 3 or 4 terminals, the last being its star point, which must be a neutral (N...) or ground (G...) (see wiring)

| Property                                                    | Pattern | Type           | Deprecated | Definition                                            | Title/Description                     |
| ----------------------------------------------------------- | ------- | -------------- | ---------- | ----------------------------------------------------- | ------------------------------------- |
| + [id](#components_items_allOf_i1_then_id )                 | No      | string         | No         | Same as [id](#components_items_allOf_i0_then_id )     | Component ID                          |
| + [type](#components_items_allOf_i1_then_type )             | No      | const          | No         | Same as [type](#components_items_allOf_i0_then_type ) | Element Type                          |
| + [cons](#components_items_allOf_i1_then_cons )             | No      | array          | No         | In #/$defs/one_connection                             | Single Connection                     |
| - [user_data](#components_items_allOf_i1_then_user_data )   | No      | object         | No         | Same as [user_data](#user_data )                      | User Data                             |
| - [in_service](#components_items_allOf_i1_then_in_service ) | No      | boolean        | No         | In #/$defs/in_service                                 | In Service Indicator                  |
| + [v_setpoint](#components_items_allOf_i1_then_v_setpoint ) | No      | number         | No         | In #/$defs/positive_number                            | Voltage Setpoint                      |
| - [i_max](#components_items_allOf_i1_then_i_max )           | No      | number or null | No         | In #/$defs/i_max                                      | Maximum Current per Phase / Conductor |

###### <a name="components_items_allOf_i1_then_id"></a>5.1.2.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i1_then_type"></a>5.1.2.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i1_then_cons"></a>5.1.2.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons`

**Title:** Single Connection

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array`                |
| **Required**   | Yes                    |
| **Defined in** | #/$defs/one_connection |

**Description:** A one element list of connections

**Example:**

```json
[
    {
        "node": "node_1",
        "phs": [
            "A",
            "C"
        ]
    }
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | 1                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                          | Description                                                                                                                                                                          |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Connection](#components_items_allOf_i1_then_cons_items) | A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used. |

###### <a name="components_items_allOf_i1_then_cons_items"></a>5.1.2.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection

**Title:** Connection

|                           |                    |
| ------------------------- | ------------------ |
| **Type**                  | `object`           |
| **Required**              | No                 |
| **Additional properties** | Any type allowed   |
| **Defined in**            | #/$defs/connection |

**Description:** A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used.

**Example:**

```json
[
    {
        "node": "node_1",
        "phs": [
            "A",
            "B",
            "C"
        ]
    },
    {
        "node": "node_2",
        "phs": [
            "A",
            "B",
            "C"
        ]
    }
]
```

| Property                                                   | Pattern | Type            | Deprecated | Definition     | Title/Description |
| ---------------------------------------------------------- | ------- | --------------- | ---------- | -------------- | ----------------- |
| + [node](#components_items_allOf_i1_then_cons_items_node ) | No      | string          | No         | -              | -                 |
| + [phs](#components_items_allOf_i1_then_cons_items_phs )   | No      | array of string | No         | In #/$defs/phs | Phases            |

###### <a name="components_items_allOf_i1_then_cons_items_node"></a>5.1.2.1.3.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection > node`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | Yes      |

###### <a name="components_items_allOf_i1_then_cons_items_phs"></a>5.1.2.1.3.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection > phs`

**Title:** Phases

|                |                   |
| -------------- | ----------------- |
| **Type**       | `array of string` |
| **Required**   | Yes               |
| **Defined in** | #/$defs/phs       |

**Description:** A list of phases for an element terminal. Each phase must match one of the phases in the connected node. The same phase can be used for several terminals (e.g. for parallel conductors).

**Examples:**

```json
[
    "A"
]
```

```json
[
    "A",
    "B",
    "C"
]
```

```json
[
    "B",
    "A",
    "C"
]
```

```json
[
    "A",
    "B",
    "C",
    "G"
]
```

**Examples:**

```json
[
    "A"
]
```

```json
[
    "A",
    "B",
    "C"
]
```

```json
[
    "B",
    "A",
    "C"
]
```

```json
[
    "A",
    "B",
    "C",
    "G"
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                        | Description |
| ------------------------------------------------------ | ----------- |
| [phs items](#components_items_allOf_i0_then_phs_items) | -           |

###### <a name="components_items_allOf_i0_then_phs_items"></a>5.1.2.1.3.1.2.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > phs > phs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

| Restrictions                      |                                                                                         |
| --------------------------------- | --------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[ABCNG][0-9]*$``` [Test](https://regex101.com/?regex=%5E%5BABCNG%5D%5B0-9%5D%2A%24) |

###### <a name="components_items_allOf_i1_then_user_data"></a>5.1.2.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i1_then_in_service"></a>5.1.2.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > in_service`

**Title:** In Service Indicator

|                |                    |
| -------------- | ------------------ |
| **Type**       | `boolean`          |
| **Required**   | No                 |
| **Default**    | `true`             |
| **Defined in** | #/$defs/in_service |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i1_then_v_setpoint"></a>5.1.2.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > v_setpoint`

**Title:** Voltage Setpoint

|                |                         |
| -------------- | ----------------------- |
| **Type**       | `number`                |
| **Required**   | Yes                     |
| **Defined in** | #/$defs/positive_number |

**Description:** Voltage magnitude setpoint in V: line to star point (lg), or line to star point times sqrt(3) (ll), according to global voltage_type

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 0 |

###### <a name="components_items_allOf_i1_then_i_max"></a>5.1.2.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > i_max`

**Title:** Maximum Current per Phase / Conductor

|                |                  |
| -------------- | ---------------- |
| **Type**       | `number or null` |
| **Required**   | No               |
| **Defined in** | #/$defs/i_max    |

**Description:** maximum current per phase or conductor, in A

#### <a name="components_items_allOf_i2"></a>5.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 2`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_4"></a>5.1.3.1. If (type = "Generator")

**Title:** Generator Component

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Any type allowed  |
| **Defined in**            | #/$defs/Generator |

**Description:** A generator, with optional voltage control

| Property                                                          | Pattern | Type             | Deprecated | Definition                                                        | Title/Description         |
| ----------------------------------------------------------------- | ------- | ---------------- | ---------- | ----------------------------------------------------------------- | ------------------------- |
| + [id](#components_items_allOf_i2_then_id )                       | No      | string           | No         | Same as [id](#components_items_allOf_i0_then_id )                 | Component ID              |
| + [type](#components_items_allOf_i2_then_type )                   | No      | const            | No         | Same as [type](#components_items_allOf_i0_then_type )             | Element Type              |
| + [cons](#components_items_allOf_i2_then_cons )                   | No      | array            | No         | Same as [cons](#components_items_allOf_i1_then_cons )             | Single Connection         |
| - [user_data](#components_items_allOf_i2_then_user_data )         | No      | object           | No         | Same as [user_data](#user_data )                                  | User Data                 |
| - [in_service](#components_items_allOf_i2_then_in_service )       | No      | boolean          | No         | Same as [in_service](#components_items_allOf_i1_then_in_service ) | In Service Indicator      |
| + [wiring](#components_items_allOf_i2_then_wiring )               | No      | enum (of string) | No         | In #/$defs/wiring                                                 | Element Wiring            |
| - [p_min](#components_items_allOf_i2_then_p_min )                 | No      | number           | No         | -                                                                 | Minimum Real Power        |
| - [p_max](#components_items_allOf_i2_then_p_max )                 | No      | number           | No         | -                                                                 | Maximum Real Power        |
| - [q_min](#components_items_allOf_i2_then_q_min )                 | No      | number           | No         | -                                                                 | Minimum Reactive Power    |
| - [q_max](#components_items_allOf_i2_then_q_max )                 | No      | number           | No         | -                                                                 | Maximum Reactive Power    |
| - [cost](#components_items_allOf_i2_then_cost )                   | No      | number           | No         | -                                                                 | Cost per Wh               |
| - [fixed_voltage](#components_items_allOf_i2_then_fixed_voltage ) | No      | boolean          | No         | -                                                                 | Voltage Control           |
| - [v_setpoint](#components_items_allOf_i2_then_v_setpoint )       | No      | number           | No         | -                                                                 | Voltage Setpoint          |
| - [is_reference](#components_items_allOf_i2_then_is_reference )   | No      | boolean          | No         | -                                                                 | Angle Reference Indicator |

###### <a name="components_items_allOf_i2_then_id"></a>5.1.3.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i2_then_type"></a>5.1.3.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i2_then_cons"></a>5.1.3.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > cons`

**Title:** Single Connection

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `array`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [cons](#components_items_allOf_i1_then_cons) |

**Description:** A one element list of connections

###### <a name="components_items_allOf_i2_then_user_data"></a>5.1.3.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i2_then_in_service"></a>5.1.3.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i2_then_wiring"></a>5.1.3.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > wiring`

**Title:** Element Wiring

|                |                    |
| -------------- | ------------------ |
| **Type**       | `enum (of string)` |
| **Required**   | Yes                |
| **Defined in** | #/$defs/wiring     |

**Description:** How a component's terminals (the phases in its connection, in order) are arranged into branches. A branch is a two-terminal path inside the component, e.g. each arm of a wye or delta load; a component's per-branch values have one value per branch. Wye has 2, 3 or 4 terminals, the last being the star point, which must be a neutral (N...) or ground (G...), with branches [1->2], [1->3, 2->3] or [1->4, 2->4, 3->4]; delta has 2 or 3 terminals, with branches [1->2] or [1->2, 2->3, 3->1]

Must be one of:
* "delta"
* "wye"

###### <a name="components_items_allOf_i2_then_p_min"></a>5.1.3.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > p_min`

**Title:** Minimum Real Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Minimum real power injection in W, (generation convention). 

###### <a name="components_items_allOf_i2_then_p_max"></a>5.1.3.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > p_max`

**Title:** Maximum Real Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |
| **Default**  | `0`      |

**Description:** Maximum real power injection in W, (generation convention).

###### <a name="components_items_allOf_i2_then_q_min"></a>5.1.3.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > q_min`

**Title:** Minimum Reactive Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Minimum reactive power injection in VA (generation convention). 

###### <a name="components_items_allOf_i2_then_q_max"></a>5.1.3.1.10. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > q_max`

**Title:** Maximum Reactive Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |
| **Default**  | `0`      |

**Description:** Maximum reactive power injection in VA (generation convention).

###### <a name="components_items_allOf_i2_then_cost"></a>5.1.3.1.11. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > cost`

**Title:** Cost per Wh

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |
| **Default**  | `0`      |

**Description:** Cost, in (cost unit) per Wh

###### <a name="components_items_allOf_i2_then_fixed_voltage"></a>5.1.3.1.12. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > fixed_voltage`

**Title:** Voltage Control

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** If true, the voltage magnitude is maintained at the setpoint.

###### <a name="components_items_allOf_i2_then_v_setpoint"></a>5.1.3.1.13. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > v_setpoint`

**Title:** Voltage Setpoint

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Voltage magnitude setpoint in V: line to star point (lg), or line to star point times sqrt(3) (ll), according to global voltage_type (for delta wiring, line to line)

###### <a name="components_items_allOf_i2_then_is_reference"></a>5.1.3.1.14. Property `e-JSON schema > components > e-JSON Component > allOf > item 2 > Generator Component > is_reference`

**Title:** Angle Reference Indicator

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

**Description:** If true, the voltage angle is referenced to zero.

#### <a name="components_items_allOf_i3"></a>5.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 3`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_5"></a>5.1.4.1. If (type = "Load")

**Title:** Load Component

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Defined in**            | #/$defs/Load     |

**Description:** A load, whose connection's terminals are arranged into branches according to its wiring. A load with a constant admittance (y) can also represent a shunt, e.g. an earthing impedance (wye on [N, G]) or a capacitor bank

| Property                                                    | Pattern | Type             | Deprecated | Definition                                                        | Title/Description                         |
| ----------------------------------------------------------- | ------- | ---------------- | ---------- | ----------------------------------------------------------------- | ----------------------------------------- |
| + [id](#components_items_allOf_i3_then_id )                 | No      | string           | No         | Same as [id](#components_items_allOf_i0_then_id )                 | Component ID                              |
| + [type](#components_items_allOf_i3_then_type )             | No      | const            | No         | Same as [type](#components_items_allOf_i0_then_type )             | Element Type                              |
| + [cons](#components_items_allOf_i3_then_cons )             | No      | array            | No         | Same as [cons](#components_items_allOf_i1_then_cons )             | Single Connection                         |
| - [user_data](#components_items_allOf_i3_then_user_data )   | No      | object           | No         | Same as [user_data](#user_data )                                  | User Data                                 |
| - [in_service](#components_items_allOf_i3_then_in_service ) | No      | boolean          | No         | Same as [in_service](#components_items_allOf_i1_then_in_service ) | In Service Indicator                      |
| + [wiring](#components_items_allOf_i3_then_wiring )         | No      | enum (of string) | No         | Same as [wiring](#components_items_allOf_i2_then_wiring )         | Element Wiring                            |
| - [s](#components_items_allOf_i3_then_s )                   | No      | array            | No         | -                                                                 | Load Nominal or Present Power Consumption |
| - [y](#components_items_allOf_i3_then_y )                   | No      | array            | No         | -                                                                 | Load Constant Admittance                  |
| - [i](#components_items_allOf_i3_then_i )                   | No      | array            | No         | -                                                                 | Load Constant Current                     |

###### <a name="components_items_allOf_i3_then_id"></a>5.1.4.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i3_then_type"></a>5.1.4.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i3_then_cons"></a>5.1.4.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > cons`

**Title:** Single Connection

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `array`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [cons](#components_items_allOf_i1_then_cons) |

**Description:** A one element list of connections

###### <a name="components_items_allOf_i3_then_user_data"></a>5.1.4.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i3_then_in_service"></a>5.1.4.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i3_then_wiring"></a>5.1.4.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > wiring`

**Title:** Element Wiring

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `enum (of string)`                               |
| **Required**           | Yes                                              |
| **Same definition as** | [wiring](#components_items_allOf_i2_then_wiring) |

**Description:** How a component's terminals (the phases in its connection, in order) are arranged into branches. A branch is a two-terminal path inside the component, e.g. each arm of a wye or delta load; a component's per-branch values have one value per branch. Wye has 2, 3 or 4 terminals, the last being the star point, which must be a neutral (N...) or ground (G...), with branches [1->2], [1->3, 2->3] or [1->4, 2->4, 3->4]; delta has 2 or 3 terminals, with branches [1->2] or [1->2, 2->3, 3->1]

###### <a name="components_items_allOf_i3_then_s"></a>5.1.4.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > s`

**Title:** Load Nominal or Present Power Consumption

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | No      |

**Description:** Complex power consumption in W, one value per branch (see wiring), can represent present or nominal consumption

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                           | Description                                |
| --------------------------------------------------------- | ------------------------------------------ |
| [complex_number](#components_items_allOf_i3_then_s_items) | Complex number, stored as [<real>, <imag>] |

###### <a name="components_items_allOf_i3_then_s_items"></a>5.1.4.1.7.1. e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > s > complex_number

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i3_then_y"></a>5.1.4.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > y`

**Title:** Load Constant Admittance

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | No      |

**Description:** Constant admittance component of the load in S, one value per branch (see wiring). This is the physical admittance G + jB, so a load consuming real power has G > 0, and a capacitor has B > 0

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                           | Description                                |
| --------------------------------------------------------- | ------------------------------------------ |
| [complex_number](#components_items_allOf_i3_then_y_items) | Complex number, stored as [<real>, <imag>] |

###### <a name="components_items_allOf_i3_then_y_items"></a>5.1.4.1.8.1. e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > y > complex_number

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i3_then_i"></a>5.1.4.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > i`

**Title:** Load Constant Current

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | No      |

**Description:** Constant current component of the load in A, one value per branch (see wiring). The current has a constant magnitude, and its angle follows the voltage v across the branch, so that the power drawn is |v| i; thus i = s_nom / |v_nom| for a load drawing s_nom at voltage magnitude |v_nom|

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 1                  |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                           | Description                                |
| --------------------------------------------------------- | ------------------------------------------ |
| [complex_number](#components_items_allOf_i3_then_i_items) | Complex number, stored as [<real>, <imag>] |

###### <a name="components_items_allOf_i3_then_i_items"></a>5.1.4.1.9.1. e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > i > complex_number

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

#### <a name="components_items_allOf_i4"></a>5.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 4`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_6"></a>5.1.5.1. If (type = "Line")

**Title:** Line Component

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Defined in**            | #/$defs/Line     |

**Description:** A line. Its two connections have the same number of phases, and its k-th conductor runs between the k-th phases of the two connections. Any phase can be used, e.g. N to N for a neutral wire, N to G for a conductor grounded at one end, or G to G for a conductor grounded at both ends

| Property                                                    | Pattern | Type           | Deprecated | Definition                                                        | Title/Description                     |
| ----------------------------------------------------------- | ------- | -------------- | ---------- | ----------------------------------------------------------------- | ------------------------------------- |
| + [id](#components_items_allOf_i4_then_id )                 | No      | string         | No         | Same as [id](#components_items_allOf_i0_then_id )                 | Component ID                          |
| + [type](#components_items_allOf_i4_then_type )             | No      | const          | No         | Same as [type](#components_items_allOf_i0_then_type )             | Element Type                          |
| + [cons](#components_items_allOf_i4_then_cons )             | No      | array          | No         | In #/$defs/two_connections                                        | Two Connections                       |
| - [user_data](#components_items_allOf_i4_then_user_data )   | No      | object         | No         | Same as [user_data](#user_data )                                  | User Data                             |
| - [in_service](#components_items_allOf_i4_then_in_service ) | No      | boolean        | No         | Same as [in_service](#components_items_allOf_i1_then_in_service ) | In Service Indicator                  |
| - [i_max](#components_items_allOf_i4_then_i_max )           | No      | number or null | No         | Same as [i_max](#components_items_allOf_i1_then_i_max )           | Maximum Current per Phase / Conductor |
| + [length](#components_items_allOf_i4_then_length )         | No      | number         | No         | -                                                                 | Line length                           |

| One of(Option)                                                                               |
| -------------------------------------------------------------------------------------------- |
| [Line Impedance per Length as Sequence Components](#components_items_allOf_i4_then_oneOf_i0) |
| [Line Impedance per Length as Phase Matrices](#components_items_allOf_i4_then_oneOf_i1)      |

###### <a name="components_items_allOf_i4_then_oneOf_i0"></a>5.1.5.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components`

**Title:** Line Impedance per Length as Sequence Components

|                           |                             |
| ------------------------- | --------------------------- |
| **Type**                  | `object`                    |
| **Required**              | No                          |
| **Additional properties** | Any type allowed            |
| **Defined in**            | #/$defs/line_impedance_z_z0 |

**Description:** Line impedance as positive and zero sequence Ohms per length unit, with optional shunt (charging) susceptances using a pi model. Negative sequence is assumed to be same as positive. This symmetric form describes the phase conductors only: any neutral and earth return are folded into the zero sequence values (z0 and b0_chg). Only the matrix form can describe other conductors, such as a neutral wire

| Property                                                     | Pattern | Type            | Deprecated | Definition                                                           | Title/Description                          |
| ------------------------------------------------------------ | ------- | --------------- | ---------- | -------------------------------------------------------------------- | ------------------------------------------ |
| + [z](#components_items_allOf_i4_then_oneOf_i0_z )           | No      | array of number | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Complex number, stored as [<real>, <imag>] |
| + [z0](#components_items_allOf_i4_then_oneOf_i0_z0 )         | No      | array of number | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Complex number, stored as [<real>, <imag>] |
| - [b_chg](#components_items_allOf_i4_then_oneOf_i0_b_chg )   | No      | number          | No         | -                                                                    | Charging Susceptance                       |
| - [b0_chg](#components_items_allOf_i4_then_oneOf_i0_b0_chg ) | No      | number          | No         | -                                                                    | Zero Sequence Charging Susceptance         |

###### <a name="components_items_allOf_i4_then_oneOf_i0_z"></a>5.1.5.1.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components > z`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | Yes                                                         |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i4_then_oneOf_i0_z0"></a>5.1.5.1.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components > z0`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | Yes                                                         |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i4_then_oneOf_i0_b_chg"></a>5.1.5.1.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components > b_chg`

**Title:** Charging Susceptance

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Total positive sequence shunt (charging) susceptance, in S per length unit; half of it is at each end of the line

###### <a name="components_items_allOf_i4_then_oneOf_i0_b0_chg"></a>5.1.5.1.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components > b0_chg`

**Title:** Zero Sequence Charging Susceptance

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Total zero sequence shunt (charging) susceptance, in S per length unit; half of it is at each end of the line. Defaults to b_chg

###### <a name="components_items_allOf_i4_then_oneOf_i1"></a>5.1.5.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices`

**Title:** Line Impedance per Length as Phase Matrices

|                           |                               |
| ------------------------- | ----------------------------- |
| **Type**                  | `object`                      |
| **Required**              | No                            |
| **Additional properties** | Any type allowed              |
| **Defined in**            | #/$defs/line_impedance_matrix |

**Description:** Line impedance as matrices per length unit, using a pi model, with one row and column per conductor, in the order of the conductors in the line's connections. This form can describe any conductors, e.g. a neutral wire, or an earth wire

| Property                                                                     | Pattern | Type  | Deprecated | Definition                | Title/Description       |
| ---------------------------------------------------------------------------- | ------- | ----- | ---------- | ------------------------- | ----------------------- |
| + [z_matrix](#components_items_allOf_i4_then_oneOf_i1_z_matrix )             | No      | array | No         | In #/$defs/complex_matrix | Series Impedance Matrix |
| - [y_shunt_matrix](#components_items_allOf_i4_then_oneOf_i1_y_shunt_matrix ) | No      | array | No         | In #/$defs/complex_matrix | Shunt Admittance Matrix |

###### <a name="components_items_allOf_i4_then_oneOf_i1_z_matrix"></a>5.1.5.1.2.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > z_matrix`

**Title:** Series Impedance Matrix

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array`                |
| **Required**   | Yes                    |
| **Defined in** | #/$defs/complex_matrix |

**Description:** Series impedance matrix, in Ohms per length unit

**Examples:**

```json
[
    [
        [
            1,
            0
        ],
        [
            1,
            1
        ]
    ],
    [
        [
            0,
            1
        ],
        [
            1,
            1
        ]
    ]
]
```

```json
[
    [
        [
            1,
            0
        ]
    ]
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                          | Description                 |
| ------------------------------------------------------------------------ | --------------------------- |
| [complex_array](#components_items_allOf_i4_then_oneOf_i1_z_matrix_items) | An array of complex numbers |

###### <a name="components_items_allOf_i4_then_oneOf_i1_z_matrix_items"></a>5.1.5.1.2.1.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > z_matrix > complex_array

|                        |                                        |
| ---------------------- | -------------------------------------- |
| **Type**               | `array`                                |
| **Required**           | No                                     |
| **Same definition as** | [v](#components_items_allOf_i0_then_v) |

**Description:** An array of complex numbers

###### <a name="components_items_allOf_i4_then_oneOf_i1_y_shunt_matrix"></a>5.1.5.1.2.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > y_shunt_matrix`

**Title:** Shunt Admittance Matrix

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array`                |
| **Required**   | No                     |
| **Defined in** | #/$defs/complex_matrix |

**Description:** Total shunt admittance matrix G + jB (mainly the line's capacitance), in S per length unit; half of it is at each end of the line

**Examples:**

```json
[
    [
        [
            1,
            0
        ],
        [
            1,
            1
        ]
    ],
    [
        [
            0,
            1
        ],
        [
            1,
            1
        ]
    ]
]
```

```json
[
    [
        [
            1,
            0
        ]
    ]
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                          | Description                 |
| ------------------------------------------------------------------------ | --------------------------- |
| [complex_array](#components_items_allOf_i4_then_oneOf_i1_z_matrix_items) | An array of complex numbers |

###### <a name="components_items_allOf_i4_then_oneOf_i1_z_matrix_items"></a>5.1.5.1.2.2.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > z_matrix > complex_array

|                        |                                        |
| ---------------------- | -------------------------------------- |
| **Type**               | `array`                                |
| **Required**           | No                                     |
| **Same definition as** | [v](#components_items_allOf_i0_then_v) |

**Description:** An array of complex numbers

###### <a name="components_items_allOf_i4_then_id"></a>5.1.5.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i4_then_type"></a>5.1.5.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i4_then_cons"></a>5.1.5.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > cons`

**Title:** Two Connections

|                |                         |
| -------------- | ----------------------- |
| **Type**       | `array`                 |
| **Required**   | Yes                     |
| **Defined in** | #/$defs/two_connections |

**Description:** A two element list of connections

**Example:**

```json
[
    {
        "node": "node_1",
        "phs": [
            "A",
            "B",
            "C"
        ]
    },
    {
        "node": "node_2",
        "phs": [
            "A",
            "B",
            "C"
        ]
    }
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                          | Description                                                                                                                                                                          |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Connection](#components_items_allOf_i4_then_cons_items) | A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used. |

###### <a name="components_items_allOf_i4_then_cons_items"></a>5.1.5.1.5.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > cons > Connection

**Title:** Connection

|                           |                                                          |
| ------------------------- | -------------------------------------------------------- |
| **Type**                  | `object`                                                 |
| **Required**              | No                                                       |
| **Additional properties** | Any type allowed                                         |
| **Same definition as**    | [Connection](#components_items_allOf_i1_then_cons_items) |

**Description:** A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used.

###### <a name="components_items_allOf_i4_then_user_data"></a>5.1.5.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i4_then_in_service"></a>5.1.5.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i4_then_i_max"></a>5.1.5.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > i_max`

**Title:** Maximum Current per Phase / Conductor

|                        |                                                |
| ---------------------- | ---------------------------------------------- |
| **Type**               | `number or null`                               |
| **Required**           | No                                             |
| **Same definition as** | [i_max](#components_items_allOf_i1_then_i_max) |

**Description:** maximum current per phase or conductor, in A

###### <a name="components_items_allOf_i4_then_length"></a>5.1.5.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > length`

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | Yes      |

**Description:** Line length

#### <a name="components_items_allOf_i5"></a>5.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 5`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_7"></a>5.1.6.1. If (type = "Connector")

**Title:** Connector Component

|                           |                   |
| ------------------------- | ----------------- |
| **Type**                  | `object`          |
| **Required**              | No                |
| **Additional properties** | Any type allowed  |
| **Defined in**            | #/$defs/Connector |

**Description:** An optionally switchable zero impedance connection between its connections, which have the same number of phases: the k-th phase of each connection is joined to the k-th phase of each of the others (not phases with the same name). E.g. [{node: b1, phs: [N]}, {node: b1, phs: [G]}] grounds b1's neutral

| Property                                                        | Pattern | Type             | Deprecated | Definition                                                        | Title/Description                     |
| --------------------------------------------------------------- | ------- | ---------------- | ---------- | ----------------------------------------------------------------- | ------------------------------------- |
| + [id](#components_items_allOf_i5_then_id )                     | No      | string           | No         | Same as [id](#components_items_allOf_i0_then_id )                 | Component ID                          |
| + [type](#components_items_allOf_i5_then_type )                 | No      | const            | No         | Same as [type](#components_items_allOf_i0_then_type )             | Element Type                          |
| + [cons](#components_items_allOf_i5_then_cons )                 | No      | array            | No         | In #/$defs/two_or_more_connections                                | Two or More Connections               |
| - [user_data](#components_items_allOf_i5_then_user_data )       | No      | object           | No         | Same as [user_data](#user_data )                                  | User Data                             |
| - [in_service](#components_items_allOf_i5_then_in_service )     | No      | boolean          | No         | Same as [in_service](#components_items_allOf_i1_then_in_service ) | In Service Indicator                  |
| - [i_max](#components_items_allOf_i5_then_i_max )               | No      | number or null   | No         | Same as [i_max](#components_items_allOf_i1_then_i_max )           | Maximum Current per Phase / Conductor |
| - [switch_state](#components_items_allOf_i5_then_switch_state ) | No      | enum (of string) | No         | -                                                                 | -                                     |

###### <a name="components_items_allOf_i5_then_id"></a>5.1.6.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i5_then_type"></a>5.1.6.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i5_then_cons"></a>5.1.6.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > cons`

**Title:** Two or More Connections

|                |                                 |
| -------------- | ------------------------------- |
| **Type**       | `array`                         |
| **Required**   | Yes                             |
| **Defined in** | #/$defs/two_or_more_connections |

**Description:** A list of connections with at least 2 elements

**Example:**

```json
[
    {
        "node": "node_1",
        "phs": [
            "A",
            "B",
            "C"
        ]
    },
    {
        "node": "node_2",
        "phs": [
            "A",
            "B",
            "C"
        ]
    }
]
```

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                          | Description                                                                                                                                                                          |
| -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Connection](#components_items_allOf_i5_then_cons_items) | A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used. |

###### <a name="components_items_allOf_i5_then_cons_items"></a>5.1.6.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > cons > Connection

**Title:** Connection

|                           |                                                          |
| ------------------------- | -------------------------------------------------------- |
| **Type**                  | `object`                                                 |
| **Required**              | No                                                       |
| **Additional properties** | Any type allowed                                         |
| **Same definition as**    | [Connection](#components_items_allOf_i1_then_cons_items) |

**Description:** A connection from an element's terminals to a node: the node ID, and the node phase to which each terminal is connected, in order. Only phases listed in the node's phs can be used.

###### <a name="components_items_allOf_i5_then_user_data"></a>5.1.6.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i5_then_in_service"></a>5.1.6.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i5_then_i_max"></a>5.1.6.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > i_max`

**Title:** Maximum Current per Phase / Conductor

|                        |                                                |
| ---------------------- | ---------------------------------------------- |
| **Type**               | `number or null`                               |
| **Required**           | No                                             |
| **Same definition as** | [i_max](#components_items_allOf_i1_then_i_max) |

**Description:** maximum current per phase or conductor, in A

###### <a name="components_items_allOf_i5_then_switch_state"></a>5.1.6.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > switch_state`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

Must be one of:
* "closed"
* "open"
* "no_switch"

#### <a name="components_items_allOf_i6"></a>5.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 6`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

##### <a name="autogenerated_heading_8"></a>5.1.7.1. If (type = "Transformer")

**Title:** Transformer Component

|                           |                     |
| ------------------------- | ------------------- |
| **Type**                  | `combining`         |
| **Required**              | No                  |
| **Additional properties** | Any type allowed    |
| **Defined in**            | #/$defs/Transformer |

**Description:** A transformer, with a connection for each side. A delta winding's connection lists its 2 or 3 terminals; a wye winding's lists its 2, 3 or 4 terminals, the last being its star point, which must be a neutral (N...) or ground (G...), whether or not the neutral is brought out (see wiring)

| Property                                                              | Pattern | Type             | Deprecated | Definition                                                           | Title/Description                                                                                                                                                                                                                                                                                                                                                                                                              |
| --------------------------------------------------------------------- | ------- | ---------------- | ---------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| - [id](#components_items_allOf_i6_then_id )                           | No      | string           | No         | Same as [id](#components_items_allOf_i0_then_id )                    | Component ID                                                                                                                                                                                                                                                                                                                                                                                                                   |
| - [type](#components_items_allOf_i6_then_type )                       | No      | const            | No         | Same as [type](#components_items_allOf_i0_then_type )                | Element Type                                                                                                                                                                                                                                                                                                                                                                                                                   |
| - [cons](#components_items_allOf_i6_then_cons )                       | No      | array            | No         | Same as [cons](#components_items_allOf_i4_then_cons )                | Two Connections                                                                                                                                                                                                                                                                                                                                                                                                                |
| - [user_data](#components_items_allOf_i6_then_user_data )             | No      | object           | No         | Same as [user_data](#user_data )                                     | User Data                                                                                                                                                                                                                                                                                                                                                                                                                      |
| - [in_service](#components_items_allOf_i6_then_in_service )           | No      | boolean          | No         | Same as [in_service](#components_items_allOf_i1_then_in_service )    | In Service Indicator                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [vector_group](#components_items_allOf_i6_then_vector_group )       | No      | string           | No         | -                                                                    | Vector group, e.g. Dyn11: the primary and secondary winding types (D, Y or Z) and the clock number. An n after a wye or zigzag winding indicates that its neutral is brought out; it's informational only                                                                                                                                                                                                                      |
| - [n_winding_pairs](#components_items_allOf_i6_then_n_winding_pairs ) | No      | number           | No         | Same as [v_base](#components_items_allOf_i0_then_v_base )            | A positive number                                                                                                                                                                                                                                                                                                                                                                                                              |
| - [nom_turns_ratio](#components_items_allOf_i6_then_nom_turns_ratio ) | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Complex number, stored as [<real>, <imag>]                                                                                                                                                                                                                                                                                                                                                                                     |
| - [v_winding_base](#components_items_allOf_i6_then_v_winding_base )   | No      | array            | No         | In #/$defs/two_positive_number_array                                 | An array containing two positive numbers                                                                                                                                                                                                                                                                                                                                                                                       |
| - [z_p](#components_items_allOf_i6_then_z_p )                         | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Series (leakage) impedance of each primary winding, in Ohms, at the winding's own terminals (i.e. not referred to the secondary; phase to phase for a delta winding), at the principal (zero) tap. It doesn't change with the tap position: taps only change the turns ratio. The impedance can be split between z_p and z_s in any way (e.g. all in one of them): at least one of them is required, and a missing one is zero |
| - [z_s](#components_items_allOf_i6_then_z_s )                         | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Series (leakage) impedance of each secondary winding, in Ohms, at the winding's own terminals (i.e. not referred to the primary; phase to phase for a delta winding), at the principal (zero) tap. It doesn't change with the tap position: taps only change the turns ratio. The impedance can be split between z_p and z_s in any way (e.g. all in one of them): at least one of them is required, and a missing one is zero |
| - [s_max](#components_items_allOf_i6_then_s_max )                     | No      | number           | No         | -                                                                    | Maximum Apparent Power                                                                                                                                                                                                                                                                                                                                                                                                         |
| - [tap_range](#components_items_allOf_i6_then_tap_range )             | No      | array of number  | No         | In #/$defs/two_number_array                                          | Tap Range                                                                                                                                                                                                                                                                                                                                                                                                                      |
| - [tap_factor](#components_items_allOf_i6_then_tap_factor )           | No      | number           | No         | -                                                                    | Tap Factor                                                                                                                                                                                                                                                                                                                                                                                                                     |
| - [tap_side](#components_items_allOf_i6_then_tap_side )               | No      | enum (of string) | No         | -                                                                    | Tap Side                                                                                                                                                                                                                                                                                                                                                                                                                       |
| - [tap_changer](#components_items_allOf_i6_then_tap_changer )         | No      | object           | No         | In #/$defs/tap_changer                                               | Tap Changer for Transformer                                                                                                                                                                                                                                                                                                                                                                                                    |
| - [taps](#components_items_allOf_i6_then_taps )                       | No      | array of number  | No         | -                                                                    | Tap Settings for Each Winding                                                                                                                                                                                                                                                                                                                                                                                                  |

| All of(Requirement)                                |
| -------------------------------------------------- |
| [item 0](#components_items_allOf_i6_then_allOf_i0) |
| [item 1](#components_items_allOf_i6_then_allOf_i1) |

###### <a name="components_items_allOf_i6_then_allOf_i0"></a>5.1.7.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > allOf > item 0`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

###### <a name="autogenerated_heading_9"></a>5.1.7.1.1.1. The following properties are required
* id
* type
* cons
* vector_group
* nom_turns_ratio
* v_winding_base

###### <a name="components_items_allOf_i6_then_allOf_i1"></a>5.1.7.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > allOf > item 1`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

| Any of(Option)                                              |
| ----------------------------------------------------------- |
| [item 0](#components_items_allOf_i6_then_allOf_i1_anyOf_i0) |
| [item 1](#components_items_allOf_i6_then_allOf_i1_anyOf_i1) |

###### <a name="components_items_allOf_i6_then_allOf_i1_anyOf_i0"></a>5.1.7.1.2.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > allOf > item 1 > anyOf > item 0`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

###### <a name="autogenerated_heading_10"></a>5.1.7.1.2.1.1. The following properties are required
* z_p

###### <a name="components_items_allOf_i6_then_allOf_i1_anyOf_i1"></a>5.1.7.1.2.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > allOf > item 1 > anyOf > item 1`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

###### <a name="autogenerated_heading_11"></a>5.1.7.1.2.2.1. The following properties are required
* z_s

###### <a name="components_items_allOf_i6_then_id"></a>5.1.7.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | No                                       |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i6_then_type"></a>5.1.7.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | No                                           |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i6_then_cons"></a>5.1.7.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > cons`

**Title:** Two Connections

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `array`                                      |
| **Required**           | No                                           |
| **Same definition as** | [cons](#components_items_allOf_i4_then_cons) |

**Description:** A two element list of connections

###### <a name="components_items_allOf_i6_then_user_data"></a>5.1.7.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i6_then_in_service"></a>5.1.7.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i6_then_vector_group"></a>5.1.7.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > vector_group`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

**Description:** Vector group, e.g. Dyn11: the primary and secondary winding types (D, Y or Z) and the clock number. An n after a wye or zigzag winding indicates that its neutral is brought out; it's informational only

###### <a name="components_items_allOf_i6_then_n_winding_pairs"></a>5.1.7.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > n_winding_pairs`

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_nom_turns_ratio"></a>5.1.7.1.10. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > nom_turns_ratio`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i6_then_v_winding_base"></a>5.1.7.1.11. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > v_winding_base`

|                |                                   |
| -------------- | --------------------------------- |
| **Type**       | `array`                           |
| **Required**   | No                                |
| **Defined in** | #/$defs/two_positive_number_array |

**Description:** An array containing two positive numbers

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                         | Description       |
| ----------------------------------------------------------------------- | ----------------- |
| [positive_number](#components_items_allOf_i6_then_v_winding_base_items) | A positive number |

###### <a name="components_items_allOf_i6_then_v_winding_base_items"></a>5.1.7.1.11.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > v_winding_base > positive_number

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_z_p"></a>5.1.7.1.12. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z_p`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Series (leakage) impedance of each primary winding, in Ohms, at the winding's own terminals (i.e. not referred to the secondary; phase to phase for a delta winding), at the principal (zero) tap. It doesn't change with the tap position: taps only change the turns ratio. The impedance can be split between z_p and z_s in any way (e.g. all in one of them): at least one of them is required, and a missing one is zero

###### <a name="components_items_allOf_i6_then_z_s"></a>5.1.7.1.13. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z_s`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Series (leakage) impedance of each secondary winding, in Ohms, at the winding's own terminals (i.e. not referred to the primary; phase to phase for a delta winding), at the principal (zero) tap. It doesn't change with the tap position: taps only change the turns ratio. The impedance can be split between z_p and z_s in any way (e.g. all in one of them): at least one of them is required, and a missing one is zero

###### <a name="components_items_allOf_i6_then_s_max"></a>5.1.7.1.14. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > s_max`

**Title:** Maximum Apparent Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Maximum apparent power, in VA

###### <a name="components_items_allOf_i6_then_tap_range"></a>5.1.7.1.15. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_range`

**Title:** Tap Range

|                |                          |
| -------------- | ------------------------ |
| **Type**       | `array of number`        |
| **Required**   | No                       |
| **Defined in** | #/$defs/two_number_array |

**Description:** Tap range, [min_tap, max_tap]

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | 2                  |
| **Max items**        | 2                  |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                | Description |
| -------------------------------------------------------------- | ----------- |
| [v items items](#components_items_allOf_i0_then_v_items_items) | -           |

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.7.1.15.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_tap_factor"></a>5.1.7.1.16. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_factor`

**Title:** Tap Factor

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** tap_factor x nom_turns_ratio is added to the turns ratio every time the tap increases by 1

###### <a name="components_items_allOf_i6_then_tap_side"></a>5.1.7.1.17. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_side`

**Title:** Tap Side

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

**Description:** Are taps on the primary or secondary side?

Must be one of:
* "primary"
* "secondary"

###### <a name="components_items_allOf_i6_then_tap_changer"></a>5.1.7.1.18. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer`

**Title:** Tap Changer for Transformer

|                           |                     |
| ------------------------- | ------------------- |
| **Type**                  | `object`            |
| **Required**              | No                  |
| **Additional properties** | Any type allowed    |
| **Defined in**            | #/$defs/tap_changer |

**Description:** Specification of a transformer's tap changer, if present

| Property                                                                      | Pattern | Type             | Deprecated | Definition                                                           | Title/Description                          |
| ----------------------------------------------------------------------------- | ------- | ---------------- | ---------- | -------------------------------------------------------------------- | ------------------------------------------ |
| + [voltage_range](#components_items_allOf_i6_then_tap_changer_voltage_range ) | No      | array            | No         | -                                                                    | -                                          |
| - [indep_taps](#components_items_allOf_i6_then_tap_changer_indep_taps )       | No      | boolean          | No         | -                                                                    | -                                          |
| + [winding_side](#components_items_allOf_i6_then_tap_changer_winding_side )   | No      | enum (of string) | No         | -                                                                    | -                                          |
| + [winding_idx](#components_items_allOf_i6_then_tap_changer_winding_idx )     | No      | Combination      | No         | -                                                                    | -                                          |
| - [ctrl](#components_items_allOf_i6_then_tap_changer_ctrl )                   | No      | enum (of string) | No         | -                                                                    | -                                          |
| - [ldc_impedance](#components_items_allOf_i6_then_tap_changer_ldc_impedance ) | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Complex number, stored as [<real>, <imag>] |
| - [delay_seconds](#components_items_allOf_i6_then_tap_changer_delay_seconds ) | No      | number           | No         | -                                                                    | -                                          |

###### <a name="components_items_allOf_i6_then_tap_changer_voltage_range"></a>5.1.7.1.18.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > voltage_range`

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | Yes     |

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                                                    | Description       |
| ---------------------------------------------------------------------------------- | ----------------- |
| [positive_number](#components_items_allOf_i6_then_tap_changer_voltage_range_items) | A positive number |

###### <a name="components_items_allOf_i6_then_tap_changer_voltage_range_items"></a>5.1.7.1.18.1.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > voltage_range > positive_number

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_tap_changer_indep_taps"></a>5.1.7.1.18.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > indep_taps`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_side"></a>5.1.7.1.18.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_side`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | Yes                |

Must be one of:
* "primary"
* "secondary"

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx"></a>5.1.7.1.18.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

| Any of(Option)                                                             |
| -------------------------------------------------------------------------- |
| [item 0](#components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i0) |
| [item 1](#components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i1) |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i0"></a>5.1.7.1.18.4.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 0 |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i1"></a>5.1.7.1.18.4.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx > anyOf > item 1`

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"avg"`

###### <a name="components_items_allOf_i6_then_tap_changer_ctrl"></a>5.1.7.1.18.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > ctrl`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |
| **Default**  | `"auto"`           |

Must be one of:
* "auto"
* "manual"

###### <a name="components_items_allOf_i6_then_tap_changer_ldc_impedance"></a>5.1.7.1.18.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > ldc_impedance`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i6_then_tap_changer_delay_seconds"></a>5.1.7.1.18.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > delay_seconds`

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_taps"></a>5.1.7.1.19. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > taps`

**Title:** Tap Settings for Each Winding

|              |                   |
| ------------ | ----------------- |
| **Type**     | `array of number` |
| **Required** | No                |

**Description:** Tap settings, one per winding pair

|                      | Array restrictions |
| -------------------- | ------------------ |
| **Min items**        | N/A                |
| **Max items**        | N/A                |
| **Items unicity**    | False              |
| **Additional items** | False              |
| **Tuple validation** | See below          |

| Each item of this array must be                          | Description |
| -------------------------------------------------------- | ----------- |
| [taps items](#components_items_allOf_i6_then_taps_items) | -           |

###### <a name="components_items_allOf_i6_then_taps_items"></a>5.1.7.1.19.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > taps > taps items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

#### <a name="components_items_type"></a>5.1.8. Property `e-JSON schema > components > e-JSON Component > type`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

Must be one of:
* "Node"
* "Infeeder"
* "Generator"
* "Load"
* "Line"
* "Connector"
* "Transformer"

----------------------------------------------------------------------------------------------------------------------------
Generated using [json-schema-for-humans](https://github.com/coveooss/json-schema-for-humans) on 2026-12-27 at 16:10:22 +1100
