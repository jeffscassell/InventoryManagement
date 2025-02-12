import { Cable } from '../types'



interface Props {
    cable: Cable
}

export default function CableDisplay(props: Props) {

    // todo add current storage location


    return (
        <div>
            <strong>Type:</strong> {props.cable.type}
            <br />
            <strong>Length:</strong> {props.cable.length}
            <br />

            {props.cable.version && <>
                <strong>Version:</strong> {props.cable.version}
                <br />
            </>}

            {props.cable.usbConnectorA && <>
                <strong>USB Connector A:</strong> {props.cable.usbConnectorA}
                <br />
            </>}

            {props.cable.usbConnectorB && <>
                <strong>USB Connector B:</strong> {props.cable.usbConnectorB}
                <br />
            </>}

            {props.cable.outputVolts && <>
                <strong>Voltage Output:</strong> {props.cable.outputVolts}
                <br />
            </>}

            {props.cable.outputMilliamps && <>
                <strong>Milliamps Output:</strong> {props.cable.outputMilliamps}
                <br />
            </>}

            <br />
            <strong>Inventory Serial:</strong> {props.cable.inventorySerial}
            <br />
            <strong>Current Holder:</strong> {props.cable.currentHolder ? props.cable.currentHolder : "Available for checkout"}
            <br />
            <br />
        </div>
    )
}
