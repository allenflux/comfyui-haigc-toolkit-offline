import { app } from "../../../scripts/app.js";
import { api } from "../../../scripts/api.js";

const PREVIEW_WIDGET_ID = "haigc.audio_preview_widget";

app.registerExtension({
    name: "haigc.AudioPreview",
    async nodeCreated(node) {
        const isStartNode = node.comfyClass === "HAIGC_LoadAudioStart";
        const isEndNode = node.comfyClass === "HAIGC_LoadAudioEnd";
        if (isStartNode || isEndNode) {
            // 1. Create Audio Preview Widget (DOM)
            const container = document.createElement("div");
            Object.assign(container.style, {
                width: "100%",
                marginTop: "10px",
                display: "flex",
                flexDirection: "column",
                alignItems: "center"
            });

            const audioEl = document.createElement("audio");
            Object.assign(audioEl, {
                controls: true,
                style: "width: 100%; height: 32px;"
            });
            container.appendChild(audioEl);

            const previewWidget = node.addDOMWidget(PREVIEW_WIDGET_ID, "audio_player", container);
            
            // 2. Create Upload Button Widget
            const audioWidget = node.widgets.find(w => w.name === "audio_file");
            const timeWidgetName = isStartNode ? "起始时间" : "结束时间";
            const timeWidget = node.widgets.find(w => w.name === timeWidgetName);

            const uploadCallback = () => {
                const fileInput = document.createElement("input");
                Object.assign(fileInput, {
                    type: "file",
                    accept: "audio/*,video/*",
                    style: "display: none",
                    onchange: async () => {
                        if (fileInput.files.length > 0) {
                            const file = fileInput.files[0];
                            const formData = new FormData();
                            formData.append("image", file);
                            formData.append("overwrite", "true");
                            formData.append("type", "input");

                            try {
                                const resp = await api.fetchApi("/upload/image", {
                                    method: "POST",
                                    body: formData,
                                });
                                
                                if (resp.status === 200) {
                                    const data = await resp.json();
                                    const filename = data.name;
                                    
                                    if (!audioWidget.options.values.includes(filename)) {
                                        audioWidget.options.values.push(filename);
                                    }
                                    audioWidget.value = filename;
                                    
                                    // Trigger callback to update preview
                                    if (audioWidget.callback) {
                                        audioWidget.callback(filename);
                                    }
                                    
                                    app.graph.setDirtyCanvas(true);
                                } else {
                                    alert("上传失败: " + resp.statusText);
                                }
                            } catch (error) {
                                alert("上传出错: " + error.message);
                            }
                        }
                    },
                });
                document.body.appendChild(fileInput);
                fileInput.click();
                document.body.removeChild(fileInput);
            };

            const uploadWidget = node.addWidget("button", "上传音频", "上传", uploadCallback);

            // 3. Reorder Widgets
            // Desired order: [audio_file, time, audio_player, upload_button]
            
            // Helper to safe remove and return widget
            const removeWidget = (w) => {
                const idx = node.widgets.indexOf(w);
                if (idx > -1) node.widgets.splice(idx, 1);
                return w;
            };

            // Remove all relevant widgets first to clear the board
            removeWidget(previewWidget);
            removeWidget(uploadWidget);
            // Note: existing widgets (audio, start, end) are already in node.widgets
            // But we need to ensure their order. 
            // Current list might be [audio, start, end] or similar.
            
            // We'll construct a new list order
            // Keep original references
            
            // Clear the array and push in correct order
            // WARNING: Directly modifying length or array is risky if LiteGraph depends on it during draw.
            // Safer to sort them or splice them into place.
            
            const desiredOrder = [
                audioWidget,
                timeWidget,
                previewWidget,
                uploadWidget
            ].filter(Boolean); // Filter out undefined just in case

            node.widgets = desiredOrder;
            
            // Resize node to fit everything
            node.setSize([node.size[0], node.size[1] + 80]);

            // 4. Implement Logic
            
            // Update Audio Source
            const updateAudio = (filename) => {
                if (!filename) return;
                const url = api.apiURL(`/view?filename=${encodeURIComponent(filename)}&type=input`);
                audioEl.src = url;
            };

            const setWidgetValue = (widget, value) => {
                if (!widget) return;
                if (widget.value !== value) {
                    widget.value = value;
                    if (widget.callback) widget.callback(value);
                    app.graph.setDirtyCanvas(true);
                }
            };

            // Hook into audio_file change
            const originalCallback = audioWidget.callback;
            audioWidget.callback = function(v) {
                updateAudio(v);
                if (originalCallback) originalCallback.call(this, v);
            };

            // Initialize audio if value exists
            if (audioWidget.value) {
                updateAudio(audioWidget.value);
            }

            // Sync Logic
            if (timeWidget) {
                const originalTimeCallback = timeWidget.callback;
                timeWidget.callback = function(v) {
                    if (audioEl.src && !isNaN(audioEl.duration)) {
                        audioEl.currentTime = v;
                    }
                    if (originalTimeCallback) originalTimeCallback.call(this, v);
                };
            }

            audioEl.addEventListener("seeked", () => {
                if (!audioEl.src || isNaN(audioEl.duration)) return;
                const t = Math.max(0, audioEl.currentTime || 0);
                setWidgetValue(timeWidget, Number(t.toFixed(3)));
            });
        }
    }
});
