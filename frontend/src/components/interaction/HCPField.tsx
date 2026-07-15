import { Controller, useFormContext } from "react-hook-form";

import {
  Autocomplete,
  TextField,
} from "@mui/material";

import { useHCPSearch } from "../../hooks/useHCPSearch";

import type { InteractionFormData } from "../../types/interaction";
import type { HCP } from "../../services/hcpService";

const HCPField = () => {
  const { control } =
    useFormContext<InteractionFormData>();

  const { data } =
    useHCPSearch();

  const options =
    data?.data.items ?? [];

  return (
    <Controller
      name="hcp_id"
      control={control}
      render={({ field }) => (
        <Autocomplete<HCP>
          options={options}
          value={
            options.find(
              (hcp) => hcp.id === field.value
            ) ?? null
          }
          isOptionEqualToValue={(a, b) =>
            a.id === b.id
          }
          getOptionLabel={(option) =>
            `${option.first_name} ${option.last_name}`
          }
          onChange={(_, value) => {
            field.onChange(
              value?.id ?? null
            );
          }}
          renderInput={(params) => (
            <TextField
              {...params}
              label="HCP Name"
              placeholder="Select HCP"
              size="small"
            />
          )}
        />
      )}
    />
  );
};

export default HCPField;