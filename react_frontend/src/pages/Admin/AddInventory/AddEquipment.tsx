import React from "react"

import { Feature } from "../../../types"
import Text from "../../../components/inputs/Text"
import Search from "../../../components/inputs/Search"
import Checkbox from "../../../components/inputs/Checkbox"
import useAxiosPrivate from "../../../hooks/useAxiosPrivate"
import { ItemTypes } from "../../../types"


export default function AddEquipment() {

    // TODO add storage location selection

    const axiosPrivate = useAxiosPrivate()

    const formStartingState = {
        name: "",
        type: "",
        manufacturer: "",
        description: "",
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
    const [feedback, setFeedback] = React.useState("")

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

    //=====================================
    // Fetch necessary data on initial load
    //=====================================

    React.useEffect(() => {
        fetchFeatures()

        fetchManufacturers()

        fetchEquipmentTypes()
    }, [])


    async function fetchDatalist(data: string): Promise<string[]> {
        try {
            const response = await axiosPrivate.get(`/${data}`)
            const fetchedData = response?.data
            return fetchedData
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
            }
            
            return Promise.reject(error)
        }
    }

    async function fetchEquipmentTypes() {
        const fetchedEquipmentTypes = await fetchDatalist("equipmentTypes")
        setEquipmentTypes(fetchedEquipmentTypes)
    }
    async function fetchManufacturers() {
        const fetchedManufacturers = await fetchDatalist("manufacturers")
        setManufacturers(fetchedManufacturers)
    }
    
    async function fetchFeatures() {
        const fetchedFeatures = await fetchDatalist("features")
        if (fetchedFeatures)
            setFeatures(fetchedFeatures.map(featureName => ({ name: featureName, checked: false })))
    }

    //===========
    // Validation
    //===========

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

    //==========
    // Functions
    //==========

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


    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        setFeedback("")

        // don't submit if there are errors
        if (Object.values(errors).some(error => error !== ""))
            return

        try {
            const response = await axiosPrivate.post(
                `/allItems/${ItemTypes.EQUIPMENT}`,
                formData
            )
            const serials = response?.data
            setInventorySerials(serials)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else if (error.response?.status === 400) {
                const validationErrors = JSON.stringify(error.response.data)
                setFeedback(`Validation errors in submission: ${validationErrors}`)
            } else {
                setFeedback("Unknown error occurred")
            }

            return
        }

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

    //===================================
    // Update form data with new features
    //===================================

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


    return (
        <>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}

            <form onSubmit={handleSubmit}>
                <Text
                    label="Equipment Name" value={formData.name} id="name" onChange={handleFormChange}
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
                    label="Equipment Type" value={formData.type} id="type" onChange={handleFormChange}
                    autoComplete="off" list={equipmentTypes} required={true}
                />
                <br />
                <br />

                <label htmlFor="description">Description</label>
                <br />
                <textarea
                    cols={50}
                    rows={6}
                    id="description"
                    name="description"
                    value={formData.description}
                    onChange={handleFormChange}
                    autoComplete="off"
                    disabled={isSubmitted}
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