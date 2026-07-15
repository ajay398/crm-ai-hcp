import {
  Card,
  CardContent,
  Grid,
  Stack,
  Typography,
} from "@mui/material";

import HCPField from "./HCPField";
import InteractionTypeField from "./InteractionTypeField";
import DateTimeSection from "./DateTimeSection";
import AttendeesField from "./AttendeesField";
import TopicsField from "./TopicsField";
import VoiceNoteSection from "./VoiceNoteSection";
import MaterialsSection from "./MaterialsSection";
import SamplesSection from "./SamplesSection";
import SentimentSection from "./SentimentSection";
import OutcomeSection from "./OutcomeSection";
import FollowUpSection from "./FollowUpSection";
import AISuggestionSection from "./AISuggestionSection";
import ActionButtons from "./ActionButtons";

const InteractionForm = () => {
  return (
    <Card
      elevation={1}
      sx={{
        borderRadius: 2,
      }}
    >
      <CardContent>
        <Typography
          variant="h6"
          sx={{
            fontWeight: 600,
            mb: 3,
          }}
        >
          Interaction Details
        </Typography>

        <Stack spacing={3}>
          <Grid container spacing={2}>
            <Grid size={{ xs: 12, md: 6 }}>
              <HCPField />
            </Grid>

            <Grid size={{ xs: 12, md: 6 }}>
              <InteractionTypeField />
            </Grid>
          </Grid>

          <DateTimeSection />

          <AttendeesField />

          <TopicsField />

          <VoiceNoteSection />

          <MaterialsSection />

          <SamplesSection />

          <SentimentSection />

          <OutcomeSection />

          <FollowUpSection />

          <AISuggestionSection />

          <ActionButtons />
        </Stack>
      </CardContent>
    </Card>
  );
};

export default InteractionForm;