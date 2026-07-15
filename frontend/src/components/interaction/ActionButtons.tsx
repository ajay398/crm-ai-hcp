import {
  Box,
  Button,
} from "@mui/material";

import { toast } from "react-toastify";
import { useFormContext } from "react-hook-form";

import type { InteractionFormData } from "../../types/interaction";
import { useCreateInteraction } from "../../hooks/useCreateInteraction";
import { mapInteractionForm } from "../../utils/interactionMapper";

const ActionButtons = () => {
  const {
    handleSubmit,
    reset,
  } = useFormContext<InteractionFormData>();

  const mutation = useCreateInteraction();

  const onSubmit = async (
    data: InteractionFormData
  ) => {
    const payload = mapInteractionForm(data);

    try {
      await mutation.mutateAsync(payload);

      toast.success(
        "Interaction saved successfully."
      );

      reset();
    } catch (error) {
      console.error(error);

      toast.error(
        "Failed to save interaction."
      );
    }
  };

  return (
    <Box
      sx={{
        display: "flex",
        justifyContent: "flex-end",
        gap: 2,
        mt: 2,
      }}
    >
      <Button
        variant="outlined"
        onClick={() => reset()}
      >
        Cancel
      </Button>

      <Button
        variant="contained"
        onClick={handleSubmit(onSubmit)}
        disabled={mutation.isPending}
      >
        {mutation.isPending
          ? "Saving..."
          : "Save Interaction"}
      </Button>
    </Box>
  );
};

export default ActionButtons;