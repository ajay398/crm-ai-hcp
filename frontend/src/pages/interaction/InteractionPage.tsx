import { Grid, Typography } from "@mui/material";

import InteractionForm from "../../components/interaction/InteractionForm";
import AIAssistantPanel from "../../components/interaction/AIAssistantPanel";

import { InteractionProvider } from "../../context/InteractionContext";

const InteractionPage = () => {
  return (
    <InteractionProvider>

      <Typography
        variant="h4"
        sx={{
          fontWeight: 700,
          mb: 3,
        }}
      >
        Log HCP Interaction
      </Typography>

      <Grid container spacing={3}>

        <Grid size={{ xs: 12, lg: 8.5 }}>
          <InteractionForm />
        </Grid>

        <Grid size={{ xs: 12, lg: 3.5 }}>
          <AIAssistantPanel />
        </Grid>

      </Grid>

    </InteractionProvider>
  );
};

export default InteractionPage;