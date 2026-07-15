import { Controller, useFormContext } from "react-hook-form";

import {
  FormControl,
  FormControlLabel,
  Radio,
  RadioGroup,
  Stack,
  Typography,
} from "@mui/material";

import type { InteractionFormData } from "../../types/interaction";

const SentimentSection = () => {
  const { control } =
    useFormContext<InteractionFormData>();

  return (
    <Stack spacing={1}>
      <Typography
        variant="subtitle1"
        sx={{ fontWeight: 600 }}
      >
        Observed / Inferred HCP Sentiment
      </Typography>

      <Controller
        name="sentiment"
        control={control}
        render={({ field }) => {

          const sentimentMap: Record<string, string> = {
            POSITIVE: "Positive",
            Positive: "Positive",

            NEUTRAL: "Neutral",
            Neutral: "Neutral",

            NEGATIVE: "Negative",
            Negative: "Negative",
          };

          return (
            <FormControl>

              <RadioGroup
                row
                {...field}
                value={
                  sentimentMap[field.value] ??
                  "Neutral"
                }
              >
                <FormControlLabel
                  value="Positive"
                  control={<Radio />}
                  label="Positive"
                />

                <FormControlLabel
                  value="Neutral"
                  control={<Radio />}
                  label="Neutral"
                />

                <FormControlLabel
                  value="Negative"
                  control={<Radio />}
                  label="Negative"
                />

              </RadioGroup>

            </FormControl>
          );
        }}
      />
    </Stack>
  );
};

export default SentimentSection;