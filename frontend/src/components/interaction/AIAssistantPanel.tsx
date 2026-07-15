import { useEffect, useRef, useState } from "react";
import {
  Box,
  Button,
  Card,
  CardContent,
  CircularProgress,
  Paper,
  Stack,
  TextField,
  Typography,
} from "@mui/material";
import { toast } from "react-toastify";
import { useInteractionContext } from "../../context/InteractionContext";
import { useAIChat } from "../../hooks/useAIChat";

interface ChatMessage {
  role: "user" | "assistant";
  text: string;
}

const AIAssistantPanel = () => {
  const { methods } = useInteractionContext();
  const { setValue, reset } = methods;
  const mutation = useAIChat();
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "assistant",
      text: "Hello! Describe your HCP interaction and I'll fill the form automatically.",
    },
  ]);
  const messagesEndRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!message.trim()) return;

    const userMessage = message;
    setMessages((prev) => [
      ...prev,
      { role: "user", text: userMessage },
    ]);
    setMessage("");

    try {
      const response = await mutation.mutateAsync({ message: userMessage });
      console.log(response);

      if (response.tool === "search_hcp") {
        const hcps = response.data ?? [];
        if (hcps.length > 0) {
          const hcp = hcps[0];
          setValue("hcp_id", hcp.id);
          setMessages((prev) => [
            ...prev,
            {
              role: "assistant",
              text: `Found ${hcp.first_name} ${hcp.last_name} (${hcp.specialty})`,
            },
          ]);
        } else {
          setMessages((prev) => [
            ...prev,
            { role: "assistant", text: "No HCP found." },
          ]);
        }
        return;
      }

      if (response.tool === "log_interaction") {
        const data = response.data;

        // HCP
        setValue("hcp_id", data.hcp_id);

        // Interaction Type
        const interactionTypeMap: Record<string, string> = {
          MEETING: "Meeting",
          Meeting: "Meeting",

          VISIT: "Visit",
          Visit: "Visit",

          CALL: "Call",
          Call: "Call",

          EMAIL: "Email",
          Email: "Email",
        };

        setValue(
          "interaction_type",
          interactionTypeMap[data.interaction_type] ?? "Meeting"
        );

        // Interaction Date
        setValue(
          "date",
          data.interaction_date
        );

        // Interaction Time
        setValue(
          "time",
          data.interaction_time
        );

        // Topics Discussed
        setValue(
          "topics_discussed",
          data.notes
        );

        // HCP Sentiment
        setValue(
          "sentiment",
          data.sentiment
        );

        // Materials Shared
        setValue(
          "materials_shared",
          data.brochure_shared ? "Yes" : "No"
        );

        // Follow-up Date
        if (data.follow_up_date) {
          setValue(
            "follow_up_date",
            data.follow_up_date
          );
        }

        toast.success("Form updated.");

        setMessages((prev) => [
          ...prev,
          {
            role: "assistant",
            text: "Interaction extracted successfully. Form updated.",
          },
        ]);

        return;
      }

      if (response.tool === "clear_form") {
        reset();
        setMessages((prev) => [
          ...prev,
          { role: "assistant", text: "Form cleared." },
        ]);
        return;
      }

      if (response.tool === "validate_data") {
        if (response.success) {
          toast.success("Validation successful.");
        } else {
          toast.error(response.message);
        }
        setMessages((prev) => [
          ...prev,
          { role: "assistant", text: response.message ?? "Validation completed.", },
        ]);
        return;
      }

      if (response.tool === "submit_interaction") {
        if (response.success) {
          toast.success("Interaction submitted.");
          reset();
        }
        setMessages((prev) => [
          ...prev,
          { role: "assistant", text: response.message ?? "Interaction submitted.", },
        ]);
        return;
      }

      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: response.message ?? "Done." },
      ]);
    } catch (error) {
      console.error(error);
      toast.error("AI request failed.");
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: "Sorry, something went wrong." },
      ]);
    }
  };

  return (
    <Card elevation={1} sx={{ borderRadius: 2, height: "100%" }}>
      <CardContent>
        <Typography
          variant="h6"
          sx={{
            fontWeight: 600,
          }}
        >
          AI Assistant
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
          Describe your interaction naturally.
        </Typography>

        <Paper
          variant="outlined"
          sx={{
            height: 520,
            p: 2,
            overflowY: "auto",
            borderRadius: 2,
            mb: 2,
          }}
        >
          <Stack spacing={2}>
            {messages.map((msg, index) => (
              <Box
                key={index}
                sx={{
                  alignSelf: msg.role === "user" ? "flex-end" : "flex-start",
                  bgcolor: msg.role === "user" ? "primary.main" : "grey.100",
                  color: msg.role === "user" ? "white" : "black",
                  px: 2,
                  py: 1,
                  borderRadius: 2,
                  maxWidth: "90%",
                }}
              >
                <Typography variant="body2">{msg.text}</Typography>
              </Box>
            ))}

            {mutation.isPending && (
              <Box sx={{ display: "flex", alignItems: "center", gap: 1 }}>
                <CircularProgress size={18} />
                <Typography variant="body2" color="text.secondary">
                  AI is thinking...
                </Typography>
              </Box>
            )}
            <div ref={messagesEndRef} />
          </Stack>
        </Paper>

        <TextField
          fullWidth
          multiline
          minRows={3}
          value={message}
          disabled={mutation.isPending}
          placeholder="Describe your interaction..."
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              handleSend();
            }
          }}
        />

        <Button
          fullWidth
          variant="contained"
          sx={{ mt: 2 }}
          onClick={handleSend}
          disabled={mutation.isPending || !message.trim()}
        >
          {mutation.isPending ? "Thinking..." : "Send"}
        </Button>
      </CardContent>
    </Card>
  );
};

export default AIAssistantPanel;
