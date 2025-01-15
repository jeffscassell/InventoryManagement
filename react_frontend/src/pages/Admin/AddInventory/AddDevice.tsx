import React from "react"

import Search from "../../../components/inputs/Search"
import Text from "../../../components/inputs/Text"
import Select from "../../../components/inputs/Select"
import Checkbox from "../../../components/inputs/Checkbox"
import { Feature, AddressTypes, Address, ItemTypes } from "../../../types"
import useAxiosPrivate from "../../../hooks/useAxiosPrivate"



export default function AddDevice() {

    // TODO add storage location selection
    // TODO add more validation

    const axiosPrivate = useAxiosPrivate()

    const formStartingState = {
        name: "",
        model: "",
        version: "",
        description: "",
        manufacturer: "",
        type: "",
        quantity: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [newFeature, setNewFeature] = React.useState("")
    const [newAddress, setNewAddress] = React.useState("")
    const [selectedAddressType, setSelectedAddressType] = React.useState("")
    const [addedAddresses, setAddedAddresses] = React.useState<Address[]>([])
    
    // fetched
    const [manufacturers, setManufacturers] = React.useState<string[]>([])
    const [features, setFeatures] = React.useState<Feature[]>([])
    const [addressTypes, setAddressTypes] = React.useState<string[]>([])
    const [deviceTypes, setDeviceTypes] = React.useState<string[]>([])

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
        </div>
    ))
    
    const addedAddressesElements = addedAddresses.map(address => (
        <li key={`${address.type}-${address.value}`}>
            {address.type}: {address.value} <button type="button" onMouseUp={() => removeAddress(address.type, address.value)} disabled={isSubmitted}>x</button>
        </li>
    ))


    //==================
    // Fetching from API
    //==================

    React.useEffect(() => {
        fetchDeviceTypes()
        fetchManufacturers()
        fetchFeatures()
        fetchAddressTypes()
    }, [])


    async function fetchDatalist(data: string): Promise<string[]> {
        try {
            const response = await axiosPrivate.get(`/api/${data}`)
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

    async function fetchDeviceTypes() {
        const fetchedDeviceTypes = await fetchDatalist("deviceTypes")
        setDeviceTypes(fetchedDeviceTypes)
    }
    async function fetchManufacturers() {
        const fetchedManufacturers = await fetchDatalist("manufacturers")
        setManufacturers(fetchedManufacturers)
    }

    async function fetchAddressTypes() {
        const fetchedAddressTypes = await fetchDatalist("addressTypes")
        setAddressTypes(fetchedAddressTypes)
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

    function handleFormChange(event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) {
        const { name, value } = event.target

        setFormData(oldFormData => ({
            ...oldFormData,
            [name]: value
        }))
    }


    function handleFeatureChange(event: React.ChangeEvent<HTMLInputElement>) {
        const { name, checked } = event.target

        setFeatures(oldDisplayedFeatures => oldDisplayedFeatures.map(feature => (
            feature.name === name ? { ...feature, checked: checked } : feature
        )))
    }


    function addNewFeature(event: React.FormEvent) {
        event.preventDefault()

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


    function addNewAddress(event: React.FormEvent) {
        event.preventDefault()

        // don't do anything if both fields aren't filled
        if (!addressTypes || !newAddress)
            return

        if (addedAddresses.length >= 5)
            return

        // don't add duplicates
        if (!addedAddresses.some(address => address.value === newAddress))
            setAddedAddresses(oldAddedAddresses => [
                ...oldAddedAddresses,
                {
                    type: selectedAddressType,
                    value: newAddress
                }
            ])

        setNewAddress("")
    }


    function removeAddress(type: string, value: string) {
        setAddedAddresses(oldAddedAddresses => oldAddedAddresses.filter(address => {
            // dunno why but the opposite version of this stopped working, everything returned false
            // and the whole object was cleared
            // return address.type !== type && address.value !== value
            if (address.type !== type || address.value !== value) {
                return true
            }
            return false
    }))
    }


    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // don't submit if there are any errors
        if (Object.values(errors).some(error => error !== ""))
            return

        try {
            const response = await axiosPrivate.post(`/api/allItems/${ItemTypes.DEVICE}`, formData)
            const serials = response?.data
            setInventorySerials(serials)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback(error.response?.data?.message)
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
        setNewAddress("")
        setAddedAddresses([])
        setInventorySerials([])
        setIsSubmitted(false)
    }

    //=================
    // Add to Form Data
    //=================

    // new features
    React.useEffect(() => {
        setFormData(oldFormData => {
            const compressedFeatures = features
                .filter(feature => feature.checked)
                .map(feature => feature.name)
            return { ...oldFormData, features: compressedFeatures }
        })
    }, [features])

    // new addresses
    React.useEffect(() => {
        setFormData(oldFormData => ({ ...oldFormData, addresses: addedAddresses }))
    }, [addedAddresses])


    return (
        <>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            <Text
                label="Device Name" id="name" required={true} autoComplete="off"
                value={formData.name} onChange={handleFormChange} disabled={isSubmitted}
            />
            <br />

            <Search
                label="Manufacturer" id="manufacturer" required={true} autoComplete="off" disabled={isSubmitted}
                onChange={handleFormChange} list={manufacturers} value={formData.manufacturer}
            />
            <br />

            <Search
                label="Device Type" id="type" required={true} autoComplete="off" disabled={isSubmitted}
                onChange={handleFormChange} list={deviceTypes} value={formData.type}
            />
            <br />

            <Text
                label="Model" id="model" autoComplete="off" value={formData.model}
                onChange={handleFormChange} disabled={isSubmitted}
            />
            <br />

            <Text
                label="Version" id="version" autoComplete="off" value={formData.version}
                onChange={handleFormChange} disabled={isSubmitted}
            />
            <br />

            <label htmlFor="description">Description</label>
            <textarea
                rows={6}
                id="description"
                name="description"
                value={formData.description}
                onChange={handleFormChange}
                autoComplete="off"
                disabled={isSubmitted}
            />
            <br />

            <form onSubmit={addNewFeature}>
                <Text
                    label="Add a Feature" id="newFeature" value={newFeature} disabled={isSubmitted}
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setNewFeature(e.target.value)}
                />
                <button disabled={isSubmitted} style={{marginLeft: "10px" }}>
                    Add New
                </button>
            </form>
            <br />

            <h3>Active Features</h3>
            {features.length > 0
                ?
                <>
                    {featuresElements}
                </>
                :
                "Error: no features found!"
            }
            <br />

            <form onSubmit={addNewAddress}>
                <Text
                    label="Add an Address (Limit 5)" value={newAddress} id="newAddress" autoComplete="off" disabled={isSubmitted}
                    onChange={(e: React.ChangeEvent<HTMLInputElement>) => setNewAddress(e.target.value)}
                />
                <Select
                    value={selectedAddressType} id="addressSelection" disabled={isSubmitted}
                    options={Object.values(AddressTypes)} style={{ marginLeft: "10px" }}
                    onChange={(e: React.ChangeEvent<HTMLSelectElement>) => setSelectedAddressType(e.target.value)}
                />
                <button disabled={isSubmitted} style={{marginLeft: "10px" }}>
                    Add New
                </button>
            </form>
            <br />

            <h3>Added Addresses</h3>
            <ul>
                {addedAddresses.length > 0
                    ? addedAddressesElements
                    : <li>None added</li>
                }
            </ul>
            <br />
            <br />

            <form onSubmit={handleSubmit}>
                <Text
                    id="quantity" value={formData.quantity} label="Quantity to Add" required={true} autoComplete="off" disabled={isSubmitted}
                    onChange={handleFormChange}
                />
                <button disabled={isSubmitted} style={{ marginLeft: "10px" }}>
                    Add to Inventory
                </button>
                <button
                    type="button" onMouseUp={handleClear}
                    disabled={!isSubmitted} style={{ marginLeft: "10px" }}
                >
                    Clear
                </button>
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