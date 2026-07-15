import { Controller, useFormContext } from "react-hook-form";

import { TextField } from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const TopicsField = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (

    <Controller

      name="topics_discussed"

      control={control}

      render={({ field }) => (

        <TextField

          {...field}

          fullWidth

          multiline

          rows={4}

          label="Topics Discussed"

        />

      )}

    />

  );

};

export default TopicsField;