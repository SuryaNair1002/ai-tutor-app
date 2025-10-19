// src/utils/api.ts
    // Updated with full backend URLs

    /**
     * Uploads a PDF file to the backend.
     * @param file - The PDF file to upload.
     * @returns Promise resolving to the JSON response from the server.
     */
    export async function uploadPDF(file: File): Promise<any> {
      const formData = new FormData();
      formData.append("pdf", file);

      try {
        const response = await fetch("http://127.0.0.1:5000/api/upload_pdf", {
          method: "POST",
          body: formData,
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const result = await response.json();
        return result;
      } catch (error) {
        console.error("Error uploading PDF:", error);
        throw error;
      }
    }

    /**
     * Sends a question to the backend for processing.
     * @param question - The question string to send.
     * @returns Promise resolving to the JSON response from the server.
     */
    export async function askQuestion(question: string): Promise<any> {
      try {
        const response = await fetch("http://127.0.0.1:5000/api/ask_question", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({ question }),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const result = await response.json();
        return result;
      } catch (error) {
        console.error("Error asking question:", error);
        throw error;
      }
    }

    /**
     * Requests video generation from the backend.
     * @param params - Parameters for video generation (e.g., topic or data).
     * @returns Promise resolving to the JSON response from the server.
     */
    export async function generateVideo(params: Record<string, any>): Promise<any> {
      try {
        const response = await fetch("http://127.0.0.1:5000/api/generate_video", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(params),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const result = await response.json();
        return result;
      } catch (error) {
        console.error("Error generating video:", error);
        throw error;
      }
    }