import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    onChange: React.ChangeEventHandler,
    required?: boolean,
    autoComplete?: string,
    disabled?: boolean
}

export default function Email(props: Props) {

    const { required, autoComplete, disabled } = {
        required: false,
        autoComplete: "on",
        disabled: false,
        ...props
    }

    return (
        <div className="form--email" style={{ display: "inline-block" }}>
            <label htmlFor={props.id}>{props.label}</label>
            <br />
            <input
                type="email"
                required={required}
                name={props.id}
                value={props.value}
                onChange={props.onChange}
                autoComplete={autoComplete}
                id={props.id}
                disabled={disabled}
            />
        </div>
    )
}
