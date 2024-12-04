import React from "react"

import Text from "../../../components/inputs/Text"
import Select from "../../../components/inputs/Select"



export default function AddIO_Cable() {

    const formStartingState = {
        cableType: "",
        length: "",
        version: "",
        description: "",
        voltsOutput: "",
        milliampsOutput: "",
        usbConnectorA: "",
        usbConnectorB: "",
        quantity: ""
    }
    const [formData, setFormData] = React.useState(formStartingState)
    const [fetchedUsbConnectors, setFetchedUsbConnectors] = React.useState<string[]>([])
    const [fetchedCableTypes, setFetchedCableTypes] = React.useState<string[]>([])
    const errorsStartingState = {
        length: "",
        voltsOutput: "",
        milliampsOutput: "",
        quantity: ""
    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [inventorySerials, setInventorySerials] = React.useState<string[]>([])
    const [isSubmitted, setIsSubmitted] = React.useState(false)

    // TODO ensure length is an integer, not float
    const LENGTH_REGEX = /^[0-9]{1,3}$/
    const POWER_REGEX = /^[0-9]{1,5}$/
    const QUANTITY_REGEX = /^[0-9]{1,2}$/



    React.useEffect(() => {
        // TODO fetch cable types from API
        setFetchedCableTypes(["Ethernet", "Power", "Power Adaptor", "USB", "Lightning", "Thunderbolt"])

        // TODO fetch USB connectors from API
        setFetchedUsbConnectors(["USB-A", "USB-B", "USB-C", "Mini", "Micro"])
    }, [])



    // VALIDATION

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
        if (formData.voltsOutput && !POWER_REGEX.test(formData.voltsOutput))
            setErrors(oldErrors => ({
                ...oldErrors,
                voltsOutput: "Must be a number no longer than 5 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                voltsOutput: ""
            }))
    }, [formData.voltsOutput])

    React.useEffect(() => {
        if (formData.milliampsOutput && !POWER_REGEX.test(formData.milliampsOutput))
            setErrors(oldErrors => ({
                ...oldErrors,
                milliampsOutput: "Must be a number no longer than 5 digits"
            }))
        else
            setErrors(oldErrors => ({
                ...oldErrors,
                milliampsOutput: ""
            }))
    }, [formData.milliampsOutput])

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



    function handleFormChange(event: React.ChangeEvent<HTMLInputElement> | React.ChangeEvent<HTMLSelectElement> | React.ChangeEvent<HTMLTextAreaElement>) {
        const { name, value } = event.currentTarget

        setFormData(oldFormData => {
            return {
                ...oldFormData,
                [name]: value
            }
        })
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // don't submit if there are errors
        if (Object.values(errors).some(error => error !== ""))
            return

        // TODO submit to API
        console.log(formData)

        // TODO catch returned inventory serials
        setInventorySerials([...Array(Number(formData.quantity))].map((_, index) => `ICF-000${index}`))

        // disable all inputs and enable the Clear button
        setIsSubmitted(true)
    }

    function handleClear() {
        setFormData(formStartingState)
        setErrors(errorsStartingState)
        setInventorySerials([])
        setIsSubmitted(false)
    }



    return (
        <>
            <form onSubmit={handleSubmit}>
                <Select
                    label="Cable Type" value={formData.cableType} id="cableType" disabled={isSubmitted}
                    onChange={handleFormChange} required={true} options={fetchedCableTypes}
                />
                <br />
                <br />

                {formData.cableType === "USB" &&
                    <>
                        <Select
                            label="USB End Connector A" id="usbConnectorA" value={formData.usbConnectorA} onChange={handleFormChange}
                            options={fetchedUsbConnectors} required={true} disabled={isSubmitted}
                        />
                        <br />
                        <br />

                        <Select
                            label="USB End Connector B" id="usbConnectorB" value={formData.usbConnectorB} onChange={handleFormChange}
                            options={fetchedUsbConnectors} required={true} disabled={isSubmitted}
                        />
                        <br />
                        <br />
                    </>
                }

                {formData.cableType === "Power Adaptor" &&
                    <>
                        <Text
                            label="Volts Output" id="voltsOutput" value={formData.voltsOutput} onChange={handleFormChange}
                            autoComplete="off" required={true} disabled={isSubmitted}
                        />
                        {errors.voltsOutput &&
                            <>
                                <br />
                                <span style={{ color: "red" }}>{errors.voltsOutput}</span>
                            </>
                        }
                        <br />
                        <br />

                        <Text
                            label="Milliamps Output" id="milliampsOutput" value={formData.milliampsOutput} onChange={handleFormChange}
                            autoComplete="off" required={true} disabled={isSubmitted}
                        />
                        {errors.milliampsOutput &&
                            <>
                                <br />
                                <span style={{ color: "red" }}>{errors.milliampsOutput}</span>
                            </>
                        }
                        <br />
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
                <br />

                <Text
                    label="Cable Version" value={formData.version} id="version" onChange={handleFormChange}
                    autoComplete="off" disabled={isSubmitted}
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