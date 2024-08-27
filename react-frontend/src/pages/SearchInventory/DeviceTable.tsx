import React from 'react'
import DataTable, { TableColumn } from 'react-data-table-component'


interface DeviceItem {
    inventory_Serial: string,
    device_name: string,
    device_model: string,
    device_modelYear: number,
    device_version: string,
    device_serialNumber: string,
    device_notes: string,
    device_manufacturer: string,
    device_type: string,
    device_features: JSX.Element,
    device_address: JSX.Element,
    inventory_location: string
}

export default function DeviceTable() {
    const features = [
        {
            name: "feature 0",
            checked: true
        }, {
            name: "feature 1",
            checked: true
        }, {
            name: "feature 2",
            checked: false
        }
    ]
    const addresses = [
        {
            name: "Ipv4",
            value: "185.107.80.231"
        }, {
            name: "Ipv6",
            value: "2001:0DB8:AC10:FE01"
        }, {
            name: "MAC",
            value: "A1:B4:C5:C1:DD:3E"
        }
    ]
    const [filterData, setFilterData] = React.useState(
    {
        number: 10,
        search: "",
        
    }
    )

    
    
    const columns: TableColumn<DeviceItem>[] = [
    { name: 'Inventory Serial', selector: (row: DeviceItem) => row.inventory_Serial, sortable: true },
    { name: 'Device Name', selector: (row: DeviceItem) => row.device_name , sortable: true},
    { name: 'Model', selector: (row: DeviceItem) => row.device_model , sortable: false},
    { name: 'Year', selector: (row: DeviceItem) => row.device_modelYear , sortable: true},
    { name: 'Version', selector: (row: DeviceItem) => row.device_version , sortable: false},
    { name: 'Serial Number', selector: (row: DeviceItem) => row.device_serialNumber , sortable: false},
    { name: 'Notes', selector: (row: DeviceItem) => row.device_notes , sortable: false},
    { name: 'Manufacturer', selector: (row: DeviceItem) => row.device_manufacturer , sortable: true},
    { name: 'Type', selector: (row: DeviceItem) => row.device_type , sortable: true},
    { name: 'Features', cell: (row: DeviceItem) => row.device_features , sortable: false},
    { name: 'Addresses', cell: (row: DeviceItem) => row.device_address , sortable: false},
    { name: 'Location', selector: (row: DeviceItem) => row.inventory_location, sortable: false }
    ]

    const inventoryData: DeviceItem[] = 
    [...Array(filterData.number)].map( (value ,index) => {
        return {
        inventory_Serial: "ICF-100" + index,
        device_name: "Device" + index,
        device_model: "xxxxxx",
        device_modelYear: 2000 + index,
        device_version: "X.x",
        device_serialNumber: "" + index,
        device_notes: "...",
        device_manufacturer: "Yi Home",
        device_type: "Camera",
        device_features: (
            <div>
                {features.map((feature) => {
                    return (
                        feature.checked ? <p>{feature.name}</p> : <></>
                    )
                })}
            </ div>
        ),
        device_address: (
            <div>
                {addresses.map((address) =>
                {
                    return (
                        <p>{address.name} : {address.value}</p>
                    )
                })}
            </ div>
        ),
        inventory_location: "Npb 2.260"
        }
    })

    return (
    <>
    <div className="device-table">Devices</div>
        <DataTable 
        columns={columns}
        data={inventoryData}
        />
    </>
    )
}
