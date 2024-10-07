import React from "react"

import Search from "../../../components/inputs/Search"
import Text from "../../../components/inputs/Text"



interface Address {
    name: string,
    value: string
}
interface Feature {
    name: string,
    checked: boolean
}

export default function AddDevice() {
    const startingState = {
        deviceName: "",
        model: "",
        version: "",
        notes: "",
        manufacturer: "",
        deviceType: "",
        addresses: [
            {
                name: "IPv4",
                value: ""
            }, {
                name: "IPv6",
                value: ""
            }, {
                name: "MAC",
                value: ""
            }
        ]
    }
    const [formData, setFormData] = React.useState(startingState)
    const [features, setFeatures] = React.useState({})
    const [manufacturers, setManufacturers] = React.useState<string[]>([])
    const [deviceTypes, setDeviceTypes] = React.useState<string[]>([])
    const errorsStartingState = {

    }
    const [errors, setErrors] = React.useState(errorsStartingState)
    const [isSubmitted, setIsSubmitted] = React.useState(false)



    React.useEffect(() => {
    // TODO fetch device types from API
    setDeviceTypes(["Camera", "Printer", "LightHub", "Thermostat"])

    // TODO fetch manufacturers from API
    setManufacturers(["Yi Home", "Corsair", "Lg", "Smthng"])
    // TODO fetch features from API
    }, [])

    function handleChange(
        event: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>,
        index?: number,
        typeName?: string
    ) {
        if (event.target instanceof HTMLInputElement) {
            const { name, value, checked } = event.target

            setFormData(oldFormData => {
                if (typeName === "features") {
                    return {
                        ...oldFormData,
                        features:
                            oldFormData.features.map((feature, loc) =>
                                loc === index ? { name: name, checked: checked } : feature
                            )
                    }
                } else if (typeName === "addresses") {
                    return {
                        ...oldFormData,
                        addresses:
                            oldFormData.addresses.map((address, loc) =>
                                loc === index ? { name: address.name, value: value } : address
                            )
                    }
                } else
                    return {
                        ...oldFormData,
                        [name]: value
                    }
            })
        } else {
            const { name, value } = event.target

            setFormData(oldFormData => {
                return {
                    ...oldFormData,
                    [name]: value
                }
            })
        }
    }

    function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
        event.preventDefault()

        // TODO submit to API

        // TODO catch returned inventory serials

        // disable inputs and enable Clear button
    }


    return (
        <form onSubmit={handleSubmit}>
            <Text label="Device Name" id="deviceName" required={true} autoComplete="off" value={formData.deviceName} onChange={handleChange} disabled={isSubmitted} />
            <br />
            <br />

            <Text label="Model" id="model" autoComplete="off" value={formData.model} onChange={handleChange} disabled={isSubmitted} />
            <br />
            <br />

            <Text label="Version" id="version" autoComplete="off" value={formData.version} onChange={handleChange} disabled={isSubmitted} />
            <br />
            <br />

            <Text label="Notes" id="notes" value={formData.notes} autoComplete="off" onChange={handleChange} disabled={isSubmitted} />
            <br />
            <br />

            <Search
                value={formData.manufacturer} id="manufacturer" required={true} autoComplete="off" disabled={isSubmitted}
                onChange={handleChange} list={manufacturers} label="Manufacturer"
            />
            <br />
            <br />

            <Search
                value={formData.deviceType} id="deviceType" required={true} autoComplete="off" disabled={isSubmitted}
                onChange={handleChange} list={deviceTypes} label="Device Type"
            />
            <br />
            <br />

            <h5>Active Features</h5>
            <div className="check-list required">
                {features.map((feature, index) => {
                    return (
                        <div key={feature.name}>
                            <label htmlFor={feature.name}>{feature.name}</label>
                            <input
                                type="checkbox"
                                className="check-list-item required"
                                name={feature.name}
                                checked={feature.checked}
                                onChange={(featuresChangeEvent) => handleChange(featuresChangeEvent, index, "features")}
                                id={feature.name}
                            />
                            <br />
                        </div>
                    )
                })}
            </div>
            <br />

            <h5>Addresses</h5>
            <br />
            <div className="address-list required">
                {formData.addresses.map((address, index) =>
                    <div key={address.name}>
                        <label htmlFor={address.name}>{address.name} : </label>
                        <input
                            type="text"
                            className="address-list-item required"
                            name="addresses"
                            value={address.value}
                            onChange={(addressChangeEvent) => handleChange(addressChangeEvent, index, "addresses")}
                            id={address.name}
                        />
                        <br />
                    </div>
                )}
            </div>

            {/* TODO add storage location selection */}
            {/* TODO add quantity selection, and modify returned serial field to include additional serials */}

        </form>
    )
}