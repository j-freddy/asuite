// Warning: Almost all Rust code is AI generated

use tauri::Manager;
use std::sync::Mutex;

#[cfg(target_os = "macos")]
use objc2_app_kit::NSWindow;

// Track document edited state
struct AppState {
    document_edited: Mutex<bool>,
}

#[tauri::command]
fn set_document_edited(app_handle: tauri::AppHandle, value: bool) -> Result<(), String> {
    // Update the state
    let state = app_handle.state::<AppState>();
    *state.document_edited.lock().unwrap() = value;

    #[cfg(target_os = "macos")]
    {
        let window = app_handle
            .get_webview_window("main")
            .ok_or("Window not found")?;
        
        let ns_window = window.ns_window().map_err(|e| e.to_string())?;
        
        unsafe {
            let window_ptr = ns_window as *mut NSWindow;
            (*window_ptr).setDocumentEdited(value);
        }
    }
    
    #[cfg(not(target_os = "macos"))]
    {
        return Err("This feature is only available on macOS".to_string());
    }
    
    Ok(())
}

#[tauri::command]
fn get_document_edited(app_handle: tauri::AppHandle) -> Result<bool, String> {
    let state = app_handle.state::<AppState>();
    let value = *state.document_edited.lock().unwrap();
    Ok(value)
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_fs::init())
        .plugin(tauri_plugin_dialog::init())
        .plugin(tauri_plugin_opener::init())
        .manage(AppState {
            document_edited: Mutex::new(false),
        })
        .invoke_handler(tauri::generate_handler![set_document_edited, get_document_edited])
        .setup(|app| {
            let window = app.get_webview_window("main").unwrap();
            let window_clone = window.clone();
            
            window.on_window_event(move |event| {
                if let tauri::WindowEvent::CloseRequested { api, .. } = event {
                    let app_handle = window_clone.app_handle().clone();
                    
                    // Check if document has unsaved changes
                    let state = app_handle.state::<AppState>();
                    let has_changes = *state.document_edited.lock().unwrap();
                    
                    if has_changes {
                        // Prevent closing
                        api.prevent_close();
                        
                        // Show confirmation dialog
                        let window_for_dialog = window_clone.clone();
                        tauri::async_runtime::spawn(async move {
                            use tauri_plugin_dialog::{DialogExt, MessageDialogButtons, MessageDialogKind};
                            
                            let answer = window_for_dialog.app_handle().dialog()
                                .message("You have unsaved changes. Are you sure you want to close?")
                                .title("Unsaved Changes")
                                .kind(MessageDialogKind::Warning)
                                .buttons(MessageDialogButtons::OkCancelCustom(
                                    "Close".to_string(),
                                    "Cancel".to_string(),
                                ))
                                .blocking_show();
                            
                            if answer {
                                // User confirmed, reset document edited state and close the window
                                let app_handle = window_for_dialog.app_handle().clone();
                                let state = app_handle.state::<AppState>();
                                *state.document_edited.lock().unwrap() = false;
                                window_for_dialog.close().unwrap();
                            }
                        });
                    }
                }
            });
            
            Ok(())
        })
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
