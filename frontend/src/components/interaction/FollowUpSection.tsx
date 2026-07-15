import { Controller, useFormContext } from "react-hook-form";

import {
  Stack,
  TextField,
  Typography,
} from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const FollowUpSection = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (

    <Stack spacing={1}>

      <Typography
        variant="subtitle1"
        sx={{ fontWeight: 600 }}
      >
        Follow-up Actions
      </Typography>

      <Controller

        name="follow_up_actions"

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

export default FollowUpSection;