import React from "react"

import Text from "../../../components/inputs/Text"
import Select from "../../../components/inputs/Select"
import useAxiosPrivate from "../../../hooks/useAxiosPrivate"
import { ItemTypes } from "../../../types"



export default function AddCable() {

    //================
    // Variables/State
    //================

    const axiosPrivate = useAxiosPrivate()

    const formStartingState = {
        type: "",
        length: "",
        version: "",
        description: "",
        outputVolts: "",
        outputMilliamps: "",
        usbConnectorA: "",
        usbConnectorB: "",
        quantity: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [fetchedUsbConnectors, setFetchedUsbConnectors] = React.useState<string[]>([])
    const [fetchedCableTypes, setFetchedCableTypes] = React.useState<string[]>([])
    const errorsStartingState = {
        length: "",
        outputVolts: "",
        outputMilliamps: "",
        quantity: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [inventorySerials, setInventorySerials] = React.useState<string[]>([])
    const [feedback, setFeedback] = React.useState("")
    const [isSubmitted, setIsSubmitted] = React.useState(false)

    //==========================
    // Validation Regex Patterns
    //==========================

    // TODO ensure length is an integer, not float
    const LENGTH_REGEX = /^[0-9]{1,3}$/
    const POWER_REGEX = /^[0-9]{1,5}$/
    const QUANTITY_REGEX = /^[0-9]{1,2}$/

    //==========
    // Functions
    //==========

    React.useEffect(() => {
        fetchCableTypes()
        fetchUsbConnectors()
    }, [])


    async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()
        setFeedback("")

        // don't submit if there are errors
        if (Object.values(errors).some(error => error !== ""))
            return

        try {
            const response = await axiosPrivate.post(
                `/api/allItems/${ItemTypes.CABLE}`,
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

        // disable all inputs and enable the Clear button
        setIsSubmitted(true)
    }


    function handleFormChange(event: React.ChangeEvent<HTMLInputElement> | React.ChangeEvent<HTMLSelectElement> | React.ChangeEvent<HTMLTextAreaElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }


    function handleClear() {
        setFormData(formStartingState)
        setErrors(errorsStartingState)
        setInventorySerials([])
        setIsSubmitted(false)
    }


    async function fetchCableTypes() {
        try {
            const response = await axiosPrivate.get("/api/cableTypes")
            const types = response?.data
            setFetchedCableTypes(types)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback("Could not retrieve author list")
            }
        }
    }
    

    async function fetchUsbConnectors() {
        try {
            const response = await axiosPrivate.get("/api/usbConnectors")
            const connectors = response?.data
            setFetchedUsbConnectors(connectors)
        } catch (error: any) {
            if (!error?.response) {
                setFeedback("No response from server")
            } else {
                setFeedback("Could not retrieve author list")
            }
        }
    }

    
    React.useEffect(() => {
        if (formData.type !== "USB")
            setFormData(oldData => ({
                ...oldData,
                usbConnectorA: "",
                usbConnectorB: ""
            })
        )

        if (formData.type !== "Power Adaptor")
            setFormData(oldData => ({
                ...oldData,
                outputVolts: "",
                outputMilliamps: ""
            })
        )
    }, [formData.type])

    //===========
    // Validation
    //===========

    React.useEffect(() => {
        if (formData.length && !LENGTH_REGEX.test(formData.length))
            setErrors(oldErrors => ({
                ...oldErrors,
                length: "Must be a number no longer than 3 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                length: ""
            }))
    }, [formData.length])

    React.useEffect(() => {
        if (formData.outputVolts && !POWER_REGEX.test(formData.outputVolts))
            setErrors(oldErrors => ({
                ...oldErrors,
                outputVolts: "Must be a number no longer than 5 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                outputVolts: ""
            }))
    }, [formData.outputVolts])

    React.useEffect(() => {
        if (formData.outputMilliamps && !POWER_REGEX.test(formData.outputMilliamps))
            setErrors(oldErrors => ({
                ...oldErrors,
                outputMilliamps: "Must be a number no longer than 5 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                outputMilliamps: ""
            }))
    }, [formData.outputMilliamps])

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
    // Component
    //==========

    return (
        <>
            {feedback && <p style={{ color: "red" }}>{feedback}</p>}
            
            <Select
                label="Cable Type" value={formData.type} id="type" disabled={isSubmitted}
                onChange={handleFormChange} required={true} options={fetchedCableTypes}
            />
            <br />

            {formData.type === "USB" &&
                <>
                    <Select
                        label="USB End Connector A" id="usbConnectorA" value={formData.usbConnectorA} onChange={handleFormChange}
                        options={fetchedUsbConnectors} required={true} disabled={isSubmitted}
                    />
                    <br />

                    <Select
                        label="USB End Connector B" id="usbConnectorB" value={formData.usbConnectorB} onChange={handleFormChange}
                        options={fetchedUsbConnectors} required={true} disabled={isSubmitted}
                    />
                    <br />
                </>
            }

            {formData.type === "Power Adaptor" &&
                <>
                    <Text
                        label="Volts Output" id="outputVolts" value={formData.outputVolts} onChange={handleFormChange}
                        autoComplete="off" required={true} disabled={isSubmitted}
                    />
                    {errors.outputVolts &&
                        <>
                            <br />
                            <span style={{ color: "red" }}>{errors.outputVolts}</span>
                        </>
                    }
                    <br />

                    <Text
                        label="Milliamps Output" id="outputMilliamps" value={formData.outputMilliamps} onChange={handleFormChange}
                        autoComplete="off" required={true} disabled={isSubmitted}
                    />
                    {errors.outputMilliamps &&
                        <>
                            <br />
                            <span style={{ color: "red" }}>{errors.outputMilliamps}</span>
                        </>
                    }
                    <br />
                </>
            }

            <Text
                label="Cable Length (Inches)" value={formData.length} id="length" onChange={handleFormChange}
                required={true} autoComplete="off" disabled={isSubmitted}
            />
            {errors.length &&
                <>
                    <br />
                    <span style={{ color: "red" }}>{errors.length}</span>
                </>
            }
            <br />

            <Text
                label="Cable Version" value={formData.version} id="version" onChange={handleFormChange}
                autoComplete="off" disabled={isSubmitted}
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
            <br />

            <form onSubmit={handleSubmit}>
                <Text
                    id="quantity" value={formData.quantity} label="Quantity to Add" required={true}
                    onChange={handleFormChange} autoComplete="off" disabled={isSubmitted}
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
                    <br />
                    <br />
                </>
            }
        </>
    )
}