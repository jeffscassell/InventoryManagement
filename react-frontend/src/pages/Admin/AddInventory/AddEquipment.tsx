import React from "react"

import { Feature } from "../../../types"
import Text from "../../../components/inputs/Text"
import Search from "../../../components/inputs/Search"
import Checkbox from "../../../components/inputs/Checkbox"


export default function AddEquipment() {

    const formStartingState = {
        equipmentName: "",
        equipmentType: "",
        manufacturer: "",
        notes: "",
        quantity: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [newFeature, setNewFeature] = React.useState("")
    const [features, setFeatures] = React.useState<Feature[]>([])
    const [manufacturers, setManufacturers] = React.useState<string[]>([])
    const [equipmentTypes, setEquipmentTypes] = React.useState<string[]>([])
    const errorsStartingState = {
        quantity: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [inventorySerials, setInventorySerials] = React.useState<string[]>([])
    const [isSubmitted, setIsSubmitted] = React.useState(false)

    const QUANTITY_REGEX = /^[0-9]{1,2}$/

    const featuresElements = features.map(feature => (
        <div key={feature.name}>
            <Checkbox
                id={feature.name} checked={feature.checked} label={feature.name}
                onChange={handleFeatureChange} disabled={isSubmitted}
            />
            <br />
        </div>
    ))



    React.useEffect(() => {
        // TODO fetch features from API
        const fetchedFeatures = ["Camera", "Wi-Fi 2.4 GHz", "Wi-Fi 5 GHz", "802.11b", "802.11g", "802.11n", "802.15.4", "Bluetooth LE"]
        setFeatures(fetchedFeatures.map(feature => ({ name: feature, checked: false })))

        // TODO fetch manufacturers from API
        setManufacturers(["Yi Home", "Corsair", "Lg", "Smthng"])

        // TODO fetched equipment types from API
        setEquipmentTypes(["Card Reader", "Wifi Capture", "Laptop", "Desktop"])
    }, [])

    // VALIDATION

    React.useEffect(() => {
        if (formData.quantity && !QUANTITY_REGEX.test(formData.quantity))
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: "Must be a number no longer than 2 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                quantity: ""
            }))
    }, [formData.quantity])



    function handleFormChange(event: React.ChangeEvent<HTMLInputElement> | React.ChangeEvent<HTMLTextAreaElement>) {
        const { name, value } = event.currentTarget
        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    function handleFeatureChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { name, checked } = event.target

        setFeatures(oldDisplayedFeatures => oldDisplayedFeatures.map(feature => (
            feature.name === name ? { ...feature, checked: checked } : feature
        )))
    }

    function addNewFeature() {
        // don't do anything if nothing is typed
        if (!newFeature)
            return

        // add the new feature only if it isn't already listed
        if (!features.some(feature => feature.name === newFeature))
            setFeatures(oldDisplayedFeatures => [
                ...oldDisplayedFeatures,
                {
                    name: newFeature,
                    checked: true
                }
            ])

        setNewFeature("")
    }

    React.useEffect(() => {
        setFormData(oldFormData => {
            const compressedFeatures = features
                .filter(feature => feature.checked)
                .map(feature => feature.name)
            return { ...oldFormData, features: compressedFeatures }
        })
    }, [features])



    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // don't submit if there are errors
        if (Object.values(errors).some(error => error !== ""))
            return

        // TODO submit to API
        console.log(formData)

        // TODO catch inventory serials returned from API
        setInventorySerials([...Array(Number(formData.quantity))].map((_, index) => `ICF-000${index}`))

        // disable inputs and enable Clear button
        setIsSubmitted(true)
    }

    function handleClear() {
        setFormData(formStartingState)
        setErrors(errorsStartingState)
        setNewFeature("")
        setFeatures(oldFeatures => oldFeatures.map(feature => ({ ...feature, checked: false })))
        setInventorySerials([])
        setIsSubmitted(false)
    }



    // TODO add storage location selection

    return (
        <>
            <form onSubmit={handleSubmit}>
                <Text
                    label="Equipment Name" value={formData.equipmentName} id="equipmentName" onChange={handleFormChange}
                    required={true} autoComplete="off"
                />
                <br />
                <br />

                <Search
                    label="Manufacturer" value={formData.manufacturer} id="manufacturer" onChange={handleFormChange}
                    autoComplete="off" list={manufacturers} required={true}
                />
                <br />
                <br />

                <Search
                    label="Equipment Type" value={formData.equipmentType} id="equipmentType" onChange={handleFormChange}
                    autoComplete="off" list={equipmentTypes} required={true}
                />
                <br />
                <br />

                <Text
                    label="Add a Feature" id="newFeature" value={newFeature} disabled={isSubmitted}
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setNewFeature(e.target.value)}
                />
                <button type="button" onMouseUp={addNewFeature} disabled={isSubmitted}>Add New</button>
                <br />
                <br />

                <h5>Active Features</h5>
                {features.length > 0
                    ?
                    <>
                        {featuresElements}
                    </>
                    :
                    "Error: no features found!"
                }
                <br />

                <Text
                    id="quantity" value={formData.quantity} label="Quantity to Add" required={true} autoComplete="off" disabled={isSubmitted}
                    onChange={handleFormChange}
                />
                <button disabled={isSubmitted}>Add to Inventory</button>
                <button type="button" onMouseUp={handleClear} disabled={!isSubmitted}>Clear</button>
                {errors.quantity &&
                    <>
                        <br />
                        <span style={{ color: "red" }}>{errors.quantity}</span>
                    </>
                }
            </form>

            {inventorySerials.length > 0 &&
                <>
                    <br />
                    <br />
                    <ol>
                        {inventorySerials.map(serial => <li key={serial}>{serial}</li>)}
                    </ol>
                </>
            }
        </>
    )
}