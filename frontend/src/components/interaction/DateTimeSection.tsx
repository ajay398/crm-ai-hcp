import { Grid, TextField } from "@mui/material";
import {
  Controller,
  useFormContext,
} from "react-hook-form";

import type { InteractionFormData } from "../../types/interaction";

const DateTimeSection = () => {

  const { control } =
    useFormContext<InteractionFormData>();

  return (
    <Grid container spacing={2}>

      <Grid size={{ xs: 12, md: 6 }}>
        <Controller
          name="date"
          control={control}
          render={({ field }) => (
            <TextField
              label="Date"
              type="date"
              fullWidth
              size="small"
              value={field.value ?? ""}
              onChange={(e) =>
                field.onChange(e.target.value)
              }
              slotProps={{
                inputLabel: {
                  shrink: true,
                },
              }}
            />
          )}
        />
      </Grid>

      <Grid size={{ xs: 12, md: 6 }}>
        <Controller
          name="time"
          control={control}
          render={({ field }) => (
            <TextField
              label="Time"
              type="time"
              fullWidth
              size="small"
              value={field.value ?? ""}
              onChange={(e) =>
                field.onChange(e.target.value)
              }
              slotProps={{
                inputLabel: {
                  shrink: true,
                },
              }}
            />
          )}
        />
      </Grid>

      <Grid size={{ xs: 12, md: 6 }}>
        <Controller
          name="follow_up_date"
          control={control}
          render={({ field }) => (
            <TextField
              label="Follow-up Date"
              type="date"
              fullWidth
              size="small"
              value={field.value ?? ""}
              onChange={(e) =>
                field.onChange(e.target.value)
              }
              slotProps={{
                inputLabel: {
                  shrink: true,
                },
              }}
            />
          )}
        />
      </Grid>

      <Grid size={{ xs: 12, md: 6 }}>
        <Controller
          name="follow_up_time"
          control={control}
          render={({ field }) => (
            <TextField
              label="Follow-up Time"
              type="time"
              fullWidth
              size="small"
              value={field.value ?? ""}
              onChange={(e) =>
                field.onChange(e.target.value)
              }
              slotProps={{
                inputLabel: {
                  shrink: true,
                },
              }}
            />
          )}
        />
      </Grid>

    </Grid>
  );
};

export default DateTimeSection;