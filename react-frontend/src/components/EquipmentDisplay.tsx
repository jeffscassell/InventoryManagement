import { Equipment } from '../types'
import { MiscUtilities as utils } from '../utils'



interface Props {
    equipment: Equipment
}

export default function EquipmentDisplay(props: Props) {

    // todo add pictures

    // todo add current storage location


    let features
    if (props.equipment.features)
        features = utils.makeListItemsFromArray(props.equipment.features)


    return (
        <div>
            <strong>Name:</strong> {props.equipment.name}
            <br />
            <strong>Manufacturer:</strong> {props.equipment.manufacturer}
            <br />
            <strong>Type:</strong> {props.equipment.type}
            <br />
            <strong>Inventory Serial:</strong> {props.equipment.inventorySerial}
            <br />

            {features && <>
                <strong>Features:</strong> <ul>{features}</ul>
                <br />
            </>}

            <strong>Current Holder:</strong> {props.equipment.currentHolder ? props.equipment.currentHolder : "Available for checkout"}
            <br />
            <br />
        </div>
    )
}
