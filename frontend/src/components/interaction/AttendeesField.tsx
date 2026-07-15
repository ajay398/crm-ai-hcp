import { Controller, useFormContext } from "react-hook-form";

import { TextField } from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const AttendeesField = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (

    <Controller

      name="attendees"

      control={control}

      render={({ field }) => (

        <TextField

          {...field}

          fullWidth

          label="Attendees"

          placeholder="Enter attendees"

          size="small"

        />

      )}

    />

  );

};

export default AttendeesField;