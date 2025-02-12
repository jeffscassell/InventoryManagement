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

export default function Password(props: Props) {

    const { required, autoComplete, disabled } = {
        required: false,
        autoComplete: "on",
        disabled: false,
        ...props
    }

    return (
        <div className="form--password" style={{ display: "inline-block" }}>
            <label htmlFor={props.id}>{required ? <strong>{props.label}*</strong> : props.label}</label>
            <br />
            <input
                type="password"
                required={required}
                autoComplete={autoComplete}
                name={props.id}
                value={props.value}
                onChange={props.onChange}
                id={props.id}
                className="text-input"
                disabled={disabled}
            />
        </div>
    )
}
