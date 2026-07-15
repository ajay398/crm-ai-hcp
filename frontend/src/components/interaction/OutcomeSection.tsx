import { Controller, useFormContext } from "react-hook-form";

import {
  Stack,
  TextField,
  Typography,
} from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const OutcomeSection = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (

    <Stack spacing={1}>

      <Typography
        variant="subtitle1"
        sx={{ fontWeight: 600 }}
      >
        Outcomes
      </Typography>

      <Controller

        name="outcomes"

        control={control}

        render={({ field }) => (

          <TextField

            {...field}

            multiline

            rows={3}

            fullWidth

          />

        )}

      />

    </Stack>

  );

};

export default OutcomeSection;