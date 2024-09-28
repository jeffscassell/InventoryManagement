import React from 'react'


export default function InventoryItemTemplate() {
    interface DeviceItem {
        inventory_Serial: string,
        device_name: string,
        device_model: string,
        device_modelYear: number,
        device_version: string,
        device_manufacturer: string,
        device_type: string,
        inventory_location: string
    }

    

    const ItemElements= ({ itemData }: {itemData: DeviceItem}) => {
            return (
                <ul>
                    {Object.keys(itemData).map((key) => (
                        <li key={key}>
                            <h5>{key in itemData ? `${key}: ${itemData[key as keyof DeviceItem]}` : null}</h5>
                        </li>
                    ))}
                </ul>
            )
        }
    
    const itemData: DeviceItem = {
            inventory_Serial: "ICF-100" + 0,
            device_name: "Device " + 0,
            device_model: "xxxxxx",
            device_modelYear: 2000 + 0,
            device_version: "X.x",
            device_manufacturer: "Yi Home",
            device_type: "Camera",
            inventory_location: "Npb 2.260"
            }
    

    return (
        <div style={{display: 'flex', flexWrap: 'wrap', alignItems: 'center'}}>
            <h1>IoT Inventory Item 0</h1>
            <div style={{flexBasis: '100%', height: 0}}></div>
            <img 
                src="https://www.nist.gov/sites/default/files/styles/960_x_960_limit/public/images/2020/05/29/shutterstock_520084003.jpg?itok=EKOx_Zrp" 
                alt="item" 
                style={{ alignContent: 'center', height: '40%', width: '40%'}}
            />
            <div style={{flexBasis: '100%', height: 0}}></div>
            <div>
                <ItemElements itemData={itemData} />
                <form>
                    <textarea placeholder='Comments'></textarea>
                </form>
            </div>
        </div>
    )
}