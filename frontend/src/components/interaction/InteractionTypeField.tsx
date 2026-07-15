import { Controller, useFormContext } from "react-hook-form";

import {
  MenuItem,
  TextField,
} from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const InteractionTypeField = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (

    <Controller

      name="interaction_type"

      control={control}

      render={({ field }) => (

        <TextField

          {...field}

          select

          fullWidth

          label="Interaction Type"

          size="small"

        >

          <MenuItem value="Meeting">
            Meeting
          </MenuItem>

          <MenuItem value="Visit">
            Visit
          </MenuItem>

          <MenuItem value="Call">
            Call
          </MenuItem>

          <MenuItem value="Email">
            Email
          </MenuItem>

        </TextField>

      )}

    />

  );

};

export default InteractionTypeField;