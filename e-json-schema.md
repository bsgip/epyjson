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
"1.0.0"
```

| Restrictions                      |                                                                                                                                              |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| **Must match regular expression** | ```^[0-9]+\.[0-9]+\.[0-9]+$``` [Test](https://regex101.com/?regex=%5E%5B0-9%5D%2B%5C.%5B0-9%5D%2B%5C.%5B0-9%5D%2B%24&testString=%221.0.0%22) |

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

**Description:** Voltage type, ll (line to line) or lg (line to ground)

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

**Description:** A network node (bus)

| Property                                                  | Pattern | Type            | Deprecated | Definition                       | Title/Description |
| --------------------------------------------------------- | ------- | --------------- | ---------- | -------------------------------- | ----------------- |
| + [id](#components_items_allOf_i0_then_id )               | No      | string          | No         | In #/$defs/component_id          | Component ID      |
| + [type](#components_items_allOf_i0_then_type )           | No      | const           | No         | In #/$defs/element_type          | Element Type      |
| + [phs](#components_items_allOf_i0_then_phs )             | No      | array of string | No         | In #/$defs/phs                   | List of Phases    |
| - [user_data](#components_items_allOf_i0_then_user_data ) | No      | object          | No         | Same as [user_data](#user_data ) | User Data         |
| - [v](#components_items_allOf_i0_then_v )                 | No      | array           | No         | In #/$defs/complex_array         | Node Voltage      |
| + [v_base](#components_items_allOf_i0_then_v_base )       | No      | number          | No         | In #/$defs/positive_number       | Node Base Voltage |
| - [lat_long](#components_items_allOf_i0_then_lat_long )   | No      | object          | No         | -                                | Node Lat/Long     |
| - [xy](#components_items_allOf_i0_then_xy )               | No      | object          | No         | -                                | Node Coordinates  |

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

**Title:** List of Phases

|                |                   |
| -------------- | ----------------- |
| **Type**       | `array of string` |
| **Required**   | Yes               |
| **Defined in** | #/$defs/phs       |

**Description:** A list of phases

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

###### <a name="components_items_allOf_i0_then_phs_items"></a>5.1.1.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > phs > phs items

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | No       |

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

**Description:** The current voltage in V for each phase, line to line or line to ground according to global voltage_type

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

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** [latitude, longitude]

###### <a name="components_items_allOf_i0_then_xy"></a>5.1.1.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > xy`

**Title:** Node Coordinates

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |

**Description:** Coordinates [x, y] e.g. for map datum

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

**Description:** Network infeeder with constant voltage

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

| Each item of this array must be                          | Description                                                                                                                  |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [Connection](#components_items_allOf_i1_then_cons_items) | A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected |

###### <a name="components_items_allOf_i1_then_cons_items"></a>5.1.2.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection

**Title:** Connection

|                           |                    |
| ------------------------- | ------------------ |
| **Type**                  | `object`           |
| **Required**              | No                 |
| **Additional properties** | Any type allowed   |
| **Defined in**            | #/$defs/connection |

**Description:** A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected

**Example:**

```json
[
    {
        "node": "node_1",
        "phs": [
            "A",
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

| Property                                                   | Pattern | Type            | Deprecated | Definition                                          | Title/Description |
| ---------------------------------------------------------- | ------- | --------------- | ---------- | --------------------------------------------------- | ----------------- |
| + [node](#components_items_allOf_i1_then_cons_items_node ) | No      | string          | No         | -                                                   | -                 |
| + [phs](#components_items_allOf_i1_then_cons_items_phs )   | No      | array of string | No         | Same as [phs](#components_items_allOf_i0_then_phs ) | List of Phases    |

###### <a name="components_items_allOf_i1_then_cons_items_node"></a>5.1.2.1.3.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection > node`

|              |          |
| ------------ | -------- |
| **Type**     | `string` |
| **Required** | Yes      |

###### <a name="components_items_allOf_i1_then_cons_items_phs"></a>5.1.2.1.3.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 1 > Infeeder Component > cons > Connection > phs`

**Title:** List of Phases

|                        |                                            |
| ---------------------- | ------------------------------------------ |
| **Type**               | `array of string`                          |
| **Required**           | Yes                                        |
| **Same definition as** | [phs](#components_items_allOf_i0_then_phs) |

**Description:** A list of phases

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

**Description:** Voltage magnitude setpoint in V, line to line or line to ground according to global voltage_type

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

##### <a name="autogenerated_heading_4"></a>5.1.3.1. If (type = "Gen")

**Title:** Generator Component

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `object`         |
| **Required**              | No               |
| **Additional properties** | Any type allowed |
| **Defined in**            | #/$defs/Gen      |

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

**Description:** Specification of load or transformer wiring; delta (LL) or wye (LG)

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

**Description:** Voltage magnitude setpoint in V, line to line or line to ground according to global voltage_type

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

**Description:** A load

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

**Description:** Specification of load or transformer wiring; delta (LL) or wye (LG)

###### <a name="components_items_allOf_i3_then_s"></a>5.1.4.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 3 > Load Component > s`

**Title:** Load Nominal or Present Power Consumption

|              |         |
| ------------ | ------- |
| **Type**     | `array` |
| **Required** | No      |

**Description:** Complex power consumption, can represent present or nominal consumption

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

**Description:** Constant admittance component of the load in S, one value per phase like s: phase to ground for wye wiring, phase to phase for delta wiring. This is the physical admittance G + jB, so a load consuming real power has G > 0, and a capacitor has B > 0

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

**Description:** Constant current component of the load in A, one value per phase like s: phase to ground for wye wiring, phase to phase for delta wiring. The current has a constant magnitude, and its angle follows the voltage v across it, so that the power drawn is |v| i; thus i = s_nom / |v_nom| for a load drawing s_nom at voltage magnitude |v_nom|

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

**Description:** A line

| Property                                                    | Pattern | Type           | Deprecated | Definition                                                        | Title/Description                     |
| ----------------------------------------------------------- | ------- | -------------- | ---------- | ----------------------------------------------------------------- | ------------------------------------- |
| + [id](#components_items_allOf_i4_then_id )                 | No      | string         | No         | Same as [id](#components_items_allOf_i0_then_id )                 | Component ID                          |
| + [type](#components_items_allOf_i4_then_type )             | No      | const          | No         | Same as [type](#components_items_allOf_i0_then_type )             | Element Type                          |
| + [cons](#components_items_allOf_i4_then_cons )             | No      | array          | No         | In #/$defs/two_connections                                        | Two Connections                       |
| - [user_data](#components_items_allOf_i4_then_user_data )   | No      | object         | No         | Same as [user_data](#user_data )                                  | User Data                             |
| - [in_service](#components_items_allOf_i4_then_in_service ) | No      | boolean        | No         | Same as [in_service](#components_items_allOf_i1_then_in_service ) | In Service Indicator                  |
| - [i_max](#components_items_allOf_i4_then_i_max )           | No      | number or null | No         | Same as [i_max](#components_items_allOf_i1_then_i_max )           | Maximum Current per Phase / Conductor |
| + [length](#components_items_allOf_i4_then_length )         | No      | number         | No         | -                                                                 | Line length                           |

| One of(Option)                                                                                      |
| --------------------------------------------------------------------------------------------------- |
| [Line Impedance per Length as Sequence Components](#components_items_allOf_i4_then_oneOf_i0)        |
| [Line Impedance per length unit as Bus Admittance Matrix](#components_items_allOf_i4_then_oneOf_i1) |
| [Line Impedance per Length as Phase Matrices](#components_items_allOf_i4_then_oneOf_i2)             |

###### <a name="components_items_allOf_i4_then_oneOf_i0"></a>5.1.5.1.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Sequence Components`

**Title:** Line Impedance per Length as Sequence Components

|                           |                             |
| ------------------------- | --------------------------- |
| **Type**                  | `object`                    |
| **Required**              | No                          |
| **Additional properties** | Any type allowed            |
| **Defined in**            | #/$defs/line_impedance_z_z0 |

**Description:** Line impedance as positive and zero sequence Ohms per length unit, with optional shunt (charging) susceptances using a pi model. Negative sequence is assumed to be same as positive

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

###### <a name="components_items_allOf_i4_then_oneOf_i1"></a>5.1.5.1.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per length unit as Bus Admittance Matrix`

**Title:** Line Impedance per length unit as Bus Admittance Matrix

|                           |                              |
| ------------------------- | ---------------------------- |
| **Type**                  | `object`                     |
| **Required**              | No                           |
| **Deprecated**            |
| **Additional properties** | Any type allowed             |
| **Defined in**            | #/$defs/line_impedance_y_bus |

**Description:** [Deprecated] This is ambiguously defined, and will be removed in a future version; use line_impedance_matrix (z_matrix and y_shunt_matrix) instead. Line impedance expressed as a bus/nodal admittance matrix, in Ohms per length unit

| Property                                                   | Pattern | Type  | Deprecated | Definition                | Title/Description                                    |
| ---------------------------------------------------------- | ------- | ----- | ---------- | ------------------------- | ---------------------------------------------------- |
| + [y_bus](#components_items_allOf_i4_then_oneOf_i1_y_bus ) | No      | array | Deprecated | In #/$defs/complex_matrix | [Deprecated] Use z_matrix and y_shunt_matrix instead |

###### <a name="components_items_allOf_i4_then_oneOf_i1_y_bus"></a>5.1.5.1.2.1. ~~Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per length unit as Bus Admittance Matrix > y_bus`~~

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array`                |
| **Required**   | Yes                    |
| **Deprecated** |
| **Defined in** | #/$defs/complex_matrix |

**Description:** [Deprecated] Use z_matrix and y_shunt_matrix instead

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

| Each item of this array must be                                       | Description                 |
| --------------------------------------------------------------------- | --------------------------- |
| [complex_array](#components_items_allOf_i4_then_oneOf_i1_y_bus_items) | An array of complex numbers |

###### <a name="components_items_allOf_i4_then_oneOf_i1_y_bus_items"></a>5.1.5.1.2.1.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per length unit as Bus Admittance Matrix > y_bus > complex_array

|                        |                                        |
| ---------------------- | -------------------------------------- |
| **Type**               | `array`                                |
| **Required**           | No                                     |
| **Same definition as** | [v](#components_items_allOf_i0_then_v) |

**Description:** An array of complex numbers

###### <a name="components_items_allOf_i4_then_oneOf_i2"></a>5.1.5.1.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices`

**Title:** Line Impedance per Length as Phase Matrices

|                           |                               |
| ------------------------- | ----------------------------- |
| **Type**                  | `object`                      |
| **Required**              | No                            |
| **Additional properties** | Any type allowed              |
| **Defined in**            | #/$defs/line_impedance_matrix |

**Description:** Line impedance as phase matrices per length unit, using a pi model. Each matrix is n x n, where n is the number of phases in each of the line's connections, and its rows and columns follow the order of the phases in the connections. A neutral conductor is included if N is among the connections' phases; otherwise the matrices are Kron reduced

| Property                                                                     | Pattern | Type  | Deprecated | Definition                | Title/Description       |
| ---------------------------------------------------------------------------- | ------- | ----- | ---------- | ------------------------- | ----------------------- |
| + [z_matrix](#components_items_allOf_i4_then_oneOf_i2_z_matrix )             | No      | array | No         | In #/$defs/complex_matrix | Series Impedance Matrix |
| - [y_shunt_matrix](#components_items_allOf_i4_then_oneOf_i2_y_shunt_matrix ) | No      | array | No         | In #/$defs/complex_matrix | Shunt Admittance Matrix |

###### <a name="components_items_allOf_i4_then_oneOf_i2_z_matrix"></a>5.1.5.1.3.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > z_matrix`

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

| Each item of this array must be                                       | Description                 |
| --------------------------------------------------------------------- | --------------------------- |
| [complex_array](#components_items_allOf_i4_then_oneOf_i1_y_bus_items) | An array of complex numbers |

###### <a name="components_items_allOf_i4_then_oneOf_i1_y_bus_items"></a>5.1.5.1.3.1.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per length unit as Bus Admittance Matrix > y_bus > complex_array

|                        |                                        |
| ---------------------- | -------------------------------------- |
| **Type**               | `array`                                |
| **Required**           | No                                     |
| **Same definition as** | [v](#components_items_allOf_i0_then_v) |

**Description:** An array of complex numbers

###### <a name="components_items_allOf_i4_then_oneOf_i2_y_shunt_matrix"></a>5.1.5.1.3.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per Length as Phase Matrices > y_shunt_matrix`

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

| Each item of this array must be                                       | Description                 |
| --------------------------------------------------------------------- | --------------------------- |
| [complex_array](#components_items_allOf_i4_then_oneOf_i1_y_bus_items) | An array of complex numbers |

###### <a name="components_items_allOf_i4_then_oneOf_i1_y_bus_items"></a>5.1.5.1.3.2.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > oneOf > Line Impedance per length unit as Bus Admittance Matrix > y_bus > complex_array

|                        |                                        |
| ---------------------- | -------------------------------------- |
| **Type**               | `array`                                |
| **Required**           | No                                     |
| **Same definition as** | [v](#components_items_allOf_i0_then_v) |

**Description:** An array of complex numbers

###### <a name="components_items_allOf_i4_then_id"></a>5.1.5.1.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > id`

**Title:** Component ID

|                        |                                          |
| ---------------------- | ---------------------------------------- |
| **Type**               | `string`                                 |
| **Required**           | Yes                                      |
| **Same definition as** | [id](#components_items_allOf_i0_then_id) |

**Description:** The component's unique ID

###### <a name="components_items_allOf_i4_then_type"></a>5.1.5.1.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > type`

**Title:** Element Type

|                        |                                              |
| ---------------------- | -------------------------------------------- |
| **Type**               | `const`                                      |
| **Required**           | Yes                                          |
| **Same definition as** | [type](#components_items_allOf_i0_then_type) |

**Description:** Element Type

###### <a name="components_items_allOf_i4_then_cons"></a>5.1.5.1.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > cons`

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

| Each item of this array must be                          | Description                                                                                                                  |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [Connection](#components_items_allOf_i4_then_cons_items) | A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected |

###### <a name="components_items_allOf_i4_then_cons_items"></a>5.1.5.1.6.1. e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > cons > Connection

**Title:** Connection

|                           |                                                          |
| ------------------------- | -------------------------------------------------------- |
| **Type**                  | `object`                                                 |
| **Required**              | No                                                       |
| **Additional properties** | Any type allowed                                         |
| **Same definition as**    | [Connection](#components_items_allOf_i1_then_cons_items) |

**Description:** A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected

###### <a name="components_items_allOf_i4_then_user_data"></a>5.1.5.1.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > user_data`

**Title:** User Data

|                           |                         |
| ------------------------- | ----------------------- |
| **Type**                  | `object`                |
| **Required**              | No                      |
| **Additional properties** | Any type allowed        |
| **Same definition as**    | [user_data](#user_data) |

**Description:** Non-e-json annotations

###### <a name="components_items_allOf_i4_then_in_service"></a>5.1.5.1.8. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > in_service`

**Title:** In Service Indicator

|                        |                                                          |
| ---------------------- | -------------------------------------------------------- |
| **Type**               | `boolean`                                                |
| **Required**           | No                                                       |
| **Default**            | `true`                                                   |
| **Same definition as** | [in_service](#components_items_allOf_i1_then_in_service) |

**Description:** If false, the component is out of service

###### <a name="components_items_allOf_i4_then_i_max"></a>5.1.5.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > i_max`

**Title:** Maximum Current per Phase / Conductor

|                        |                                                |
| ---------------------- | ---------------------------------------------- |
| **Type**               | `number or null`                               |
| **Required**           | No                                             |
| **Same definition as** | [i_max](#components_items_allOf_i1_then_i_max) |

**Description:** maximum current per phase or conductor, in A

###### <a name="components_items_allOf_i4_then_length"></a>5.1.5.1.10. Property `e-JSON schema > components > e-JSON Component > allOf > item 4 > Line Component > length`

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

**Description:** An optionally switchable zero impedance connection between terminals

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

| Each item of this array must be                          | Description                                                                                                                  |
| -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| [Connection](#components_items_allOf_i5_then_cons_items) | A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected |

###### <a name="components_items_allOf_i5_then_cons_items"></a>5.1.6.1.3.1. e-JSON schema > components > e-JSON Component > allOf > item 5 > Connector Component > cons > Connection

**Title:** Connection

|                           |                                                          |
| ------------------------- | -------------------------------------------------------- |
| **Type**                  | `object`                                                 |
| **Required**              | No                                                       |
| **Additional properties** | Any type allowed                                         |
| **Same definition as**    | [Connection](#components_items_allOf_i1_then_cons_items) |

**Description:** A list of connections from element terminals. Each connection gives the node ID and phases to which the element is connected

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

**Description:** A transformer

| Property                                                              | Pattern | Type             | Deprecated | Definition                                                           | Title/Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| --------------------------------------------------------------------- | ------- | ---------------- | ---------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| - [id](#components_items_allOf_i6_then_id )                           | No      | string           | No         | Same as [id](#components_items_allOf_i0_then_id )                    | Component ID                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| - [type](#components_items_allOf_i6_then_type )                       | No      | const            | No         | Same as [type](#components_items_allOf_i0_then_type )                | Element Type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| - [cons](#components_items_allOf_i6_then_cons )                       | No      | array            | No         | Same as [cons](#components_items_allOf_i4_then_cons )                | Two Connections                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| - [user_data](#components_items_allOf_i6_then_user_data )             | No      | object           | No         | Same as [user_data](#user_data )                                     | User Data                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| - [in_service](#components_items_allOf_i6_then_in_service )           | No      | boolean          | No         | Same as [in_service](#components_items_allOf_i1_then_in_service )    | In Service Indicator                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| - [vector_group](#components_items_allOf_i6_then_vector_group )       | No      | string           | No         | -                                                                    | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [n_winding_pairs](#components_items_allOf_i6_then_n_winding_pairs ) | No      | number           | No         | Same as [v_base](#components_items_allOf_i0_then_v_base )            | A positive number                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [is_grounded_p](#components_items_allOf_i6_then_is_grounded_p )     | No      | boolean          | No         | -                                                                    | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [is_grounded_s](#components_items_allOf_i6_then_is_grounded_s )     | No      | boolean          | No         | -                                                                    | -                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [nom_turns_ratio](#components_items_allOf_i6_then_nom_turns_ratio ) | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Complex number, stored as [<real>, <imag>]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| - [v_winding_base](#components_items_allOf_i6_then_v_winding_base )   | No      | array            | No         | In #/$defs/two_positive_number_array                                 | An array containing two positive numbers                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| - [z_p](#components_items_allOf_i6_then_z_p )                         | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Series (leakage) impedance of each primary winding, in Ohms, as seen across the winding at its own voltage, i.e. not referred to the secondary; for a delta winding, this is phase to phase. It doesn't change with the tap position. The total series impedance referred to the primary is z_p + \|r\|^2 z_s, where r is the primary to secondary turns ratio (nom_turns_ratio, adjusted for the tap position). The impedance can be split between z_p and z_s in any way: at least one of them is required, and a missing one is zero     |
| - [z_s](#components_items_allOf_i6_then_z_s )                         | No      | array of number  | No         | Same as [two_number_array](#components_items_allOf_i0_then_v_items ) | Series (leakage) impedance of each secondary winding, in Ohms, as seen across the winding at its own voltage, i.e. not referred to the primary; for a delta winding, this is phase to phase. It doesn't change with the tap position. The total series impedance referred to the secondary is z_s + z_p / \|r\|^2, where r is the primary to secondary turns ratio (nom_turns_ratio, adjusted for the tap position). The impedance can be split between z_p and z_s in any way: at least one of them is required, and a missing one is zero |
| - [z0_p](#components_items_allOf_i6_then_z0_p )                       | No      | array of number  | Deprecated | In #/$defs/complex_number                                            | [Deprecated] This has never been defined, and will be removed in a future version                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [z0_s](#components_items_allOf_i6_then_z0_s )                       | No      | array of number  | Deprecated | In #/$defs/complex_number                                            | [Deprecated] This has never been defined, and will be removed in a future version                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| - [s_max](#components_items_allOf_i6_then_s_max )                     | No      | number           | No         | -                                                                    | Maximum Apparent Power                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| - [tap_range](#components_items_allOf_i6_then_tap_range )             | No      | array of number  | No         | In #/$defs/two_number_array                                          | Tap Range                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| - [tap_factor](#components_items_allOf_i6_then_tap_factor )           | No      | number           | No         | -                                                                    | Tap Factor                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| - [tap_side](#components_items_allOf_i6_then_tap_side )               | No      | enum (of string) | No         | -                                                                    | Tap Side                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| - [tap_changer](#components_items_allOf_i6_then_tap_changer )         | No      | object           | No         | In #/$defs/tap_changer                                               | Tap Changer for Transformer                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| - [taps](#components_items_allOf_i6_then_taps )                       | No      | array of number  | No         | -                                                                    | Tap Settings for Each Winding                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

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

###### <a name="components_items_allOf_i6_then_n_winding_pairs"></a>5.1.7.1.9. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > n_winding_pairs`

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_is_grounded_p"></a>5.1.7.1.10. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > is_grounded_p`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

###### <a name="components_items_allOf_i6_then_is_grounded_s"></a>5.1.7.1.11. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > is_grounded_s`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |

###### <a name="components_items_allOf_i6_then_nom_turns_ratio"></a>5.1.7.1.12. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > nom_turns_ratio`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i6_then_v_winding_base"></a>5.1.7.1.13. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > v_winding_base`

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

###### <a name="components_items_allOf_i6_then_v_winding_base_items"></a>5.1.7.1.13.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > v_winding_base > positive_number

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_z_p"></a>5.1.7.1.14. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z_p`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Series (leakage) impedance of each primary winding, in Ohms, as seen across the winding at its own voltage, i.e. not referred to the secondary; for a delta winding, this is phase to phase. It doesn't change with the tap position. The total series impedance referred to the primary is z_p + |r|^2 z_s, where r is the primary to secondary turns ratio (nom_turns_ratio, adjusted for the tap position). The impedance can be split between z_p and z_s in any way: at least one of them is required, and a missing one is zero

###### <a name="components_items_allOf_i6_then_z_s"></a>5.1.7.1.15. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z_s`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Series (leakage) impedance of each secondary winding, in Ohms, as seen across the winding at its own voltage, i.e. not referred to the primary; for a delta winding, this is phase to phase. It doesn't change with the tap position. The total series impedance referred to the secondary is z_s + z_p / |r|^2, where r is the primary to secondary turns ratio (nom_turns_ratio, adjusted for the tap position). The impedance can be split between z_p and z_s in any way: at least one of them is required, and a missing one is zero

###### <a name="components_items_allOf_i6_then_z0_p"></a>5.1.7.1.16. ~~Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z0_p`~~

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array of number`      |
| **Required**   | No                     |
| **Deprecated** |
| **Defined in** | #/$defs/complex_number |

**Description:** [Deprecated] This has never been defined, and will be removed in a future version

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

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.7.1.16.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_z0_s"></a>5.1.7.1.17. ~~Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > z0_s`~~

|                |                        |
| -------------- | ---------------------- |
| **Type**       | `array of number`      |
| **Required**   | No                     |
| **Deprecated** |
| **Defined in** | #/$defs/complex_number |

**Description:** [Deprecated] This has never been defined, and will be removed in a future version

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

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.7.1.17.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_s_max"></a>5.1.7.1.18. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > s_max`

**Title:** Maximum Apparent Power

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** Maximum apparent power, in VA

###### <a name="components_items_allOf_i6_then_tap_range"></a>5.1.7.1.19. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_range`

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

###### <a name="components_items_allOf_i0_then_v_items_items"></a>5.1.7.1.19.1. e-JSON schema > components > e-JSON Component > allOf > item 0 > Node Component > v > v items > v items items

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_tap_factor"></a>5.1.7.1.20. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_factor`

**Title:** Tap Factor

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

**Description:** tap_factor x nom_turns_ratio is added to the turns ratio every time the tap increases by 1

###### <a name="components_items_allOf_i6_then_tap_side"></a>5.1.7.1.21. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_side`

**Title:** Tap Side

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |

**Description:** Are taps on the primary or secondary side?

Must be one of:
* "primary"
* "secondary"

###### <a name="components_items_allOf_i6_then_tap_changer"></a>5.1.7.1.22. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer`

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

###### <a name="components_items_allOf_i6_then_tap_changer_voltage_range"></a>5.1.7.1.22.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > voltage_range`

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

###### <a name="components_items_allOf_i6_then_tap_changer_voltage_range_items"></a>5.1.7.1.22.1.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > voltage_range > positive_number

|                        |                                                  |
| ---------------------- | ------------------------------------------------ |
| **Type**               | `number`                                         |
| **Required**           | No                                               |
| **Same definition as** | [v_base](#components_items_allOf_i0_then_v_base) |

**Description:** A positive number

###### <a name="components_items_allOf_i6_then_tap_changer_indep_taps"></a>5.1.7.1.22.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > indep_taps`

|              |           |
| ------------ | --------- |
| **Type**     | `boolean` |
| **Required** | No        |
| **Default**  | `false`   |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_side"></a>5.1.7.1.22.3. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_side`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | Yes                |

Must be one of:
* "primary"
* "secondary"

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx"></a>5.1.7.1.22.4. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx`

|                           |                  |
| ------------------------- | ---------------- |
| **Type**                  | `combining`      |
| **Required**              | Yes              |
| **Additional properties** | Any type allowed |

| Any of(Option)                                                             |
| -------------------------------------------------------------------------- |
| [item 0](#components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i0) |
| [item 1](#components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i1) |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i0"></a>5.1.7.1.22.4.1. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx > anyOf > item 0`

|              |           |
| ------------ | --------- |
| **Type**     | `integer` |
| **Required** | No        |

| Restrictions |        |
| ------------ | ------ |
| **Minimum**  | &ge; 0 |

###### <a name="components_items_allOf_i6_then_tap_changer_winding_idx_anyOf_i1"></a>5.1.7.1.22.4.2. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > winding_idx > anyOf > item 1`

|              |         |
| ------------ | ------- |
| **Type**     | `const` |
| **Required** | No      |

Specific value: `"avg"`

###### <a name="components_items_allOf_i6_then_tap_changer_ctrl"></a>5.1.7.1.22.5. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > ctrl`

|              |                    |
| ------------ | ------------------ |
| **Type**     | `enum (of string)` |
| **Required** | No                 |
| **Default**  | `"auto"`           |

Must be one of:
* "auto"
* "manual"

###### <a name="components_items_allOf_i6_then_tap_changer_ldc_impedance"></a>5.1.7.1.22.6. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > ldc_impedance`

|                        |                                                             |
| ---------------------- | ----------------------------------------------------------- |
| **Type**               | `array of number`                                           |
| **Required**           | No                                                          |
| **Same definition as** | [two_number_array](#components_items_allOf_i0_then_v_items) |

**Description:** Complex number, stored as [<real>, <imag>]

###### <a name="components_items_allOf_i6_then_tap_changer_delay_seconds"></a>5.1.7.1.22.7. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > tap_changer > delay_seconds`

|              |          |
| ------------ | -------- |
| **Type**     | `number` |
| **Required** | No       |

###### <a name="components_items_allOf_i6_then_taps"></a>5.1.7.1.23. Property `e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > taps`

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

###### <a name="components_items_allOf_i6_then_taps_items"></a>5.1.7.1.23.1. e-JSON schema > components > e-JSON Component > allOf > item 6 > Transformer Component > taps > taps items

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
* "Gen"
* "Load"
* "Line"
* "Connector"
* "Transformer"

----------------------------------------------------------------------------------------------------------------------------
Generated using [json-schema-for-humans](https://github.com/coveooss/json-schema-for-humans) on 2026-12-20 at 21:54:14 +1100
