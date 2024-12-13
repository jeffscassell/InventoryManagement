import { Device } from '../types'
import { MiscUtilities as utils } from '../utils'



interface Props {
    device: Device
}

export default function DeviceDisplay(props: Props) {

    // todo add current storage location

    let features
    if (props.device.features)
        features = utils.makeListItemsFromArray(props.device.features)

    let addressList
    if (props.device.addresses && props.device.addresses.length > 0) {
        addressList = props.device.addresses.map(address => {
            return (<li key={`${address.type}-${address.value}`}>
                {address.type} -- {address.value}
            </li>)
        })
    }


    return (
        <div>
            <strong>Name:</strong> {props.device.name}
            <br />
            <strong>Manufacturer:</strong> {props.device.manufacturer}
            <br />
            <strong>Type:</strong> {props.device.type}
            <br />

            {props.device.model && <>
                <strong>Model:</strong> {props.device.model}
                <br />
            </>}

            {props.device.version && <>
                <strong>Version:</strong> {props.device.version}
                <br />
            </>}

            {features && <>
                <strong>Features:</strong> <ul id="features">{features}</ul>
            </>}

            {addressList && <>
                <strong>Addresses:</strong> <ul id="addresses">{addressList}</ul>
            </>}

            <br />
            <strong>Inventory Serial:</strong> {props.device.inventorySerial}
            <br />
            <strong>Current Holder:</strong> {props.device.currentHolder ? props.device.currentHolder : "Available for checkout"}
            <br />
            <br />
        </div>
    )
}
