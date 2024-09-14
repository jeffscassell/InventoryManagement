import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    handleChange: React.ChangeEventHandler,
    required?: boolean,
    autoComplete?: string
}

export default function Email(props: Props) {

    const { required, autoComplete } = {
        required: false,
        autoComplete: "on",
        ...props
    }

    return (
        <div className="form--email">
            <label htmlFor={props.id}>{props.label}</label>
            <br />
            <input
                type="email"
                required={required}
                name={props.id}
                value={props.value}
                onChange={props.handleChange}
                autoComplete={autoComplete}
                id={props.id}
            />
        </div>
    )
}
