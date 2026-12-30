use std::env;
use std::io::ErrorKind;
use std::path::PathBuf;
use std::process::{Command, ExitCode};

fn main() -> ExitCode {
    let manifest_dir = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    let Some(repository_root) = manifest_dir.ancestors().nth(2) else {
        eprintln!("Could not resolve the repository root.");
        return ExitCode::from(2);
    };
    let script = repository_root.join("umber_finch_check.py");
    if !script.is_file() {
        eprintln!("Scanner source not found: {}", script.display());
        return ExitCode::from(2);
    }

    let candidates: Vec<(&str, Vec<&str>)> = if cfg!(windows) {
        vec![("py", vec!["-3"]), ("python", vec![])]
    } else {
        vec![("python3", vec![]), ("python", vec![])]
    };
    let forwarded: Vec<_> = env::args_os().skip(1).collect();

    for (executable, prefix) in candidates {
        let mut command = Command::new(executable);
        command.args(prefix).arg(&script).args(&forwarded);
        command.current_dir(repository_root);
        match command.status() {
            Ok(status) => {
                let code = status.code().unwrap_or(1).clamp(0, 255) as u8;
                return ExitCode::from(code);
            }
            Err(error) if error.kind() == ErrorKind::NotFound => continue,
            Err(error) => {
                eprintln!("Could not start Python: {error}");
                return ExitCode::from(1);
            }
        }
    }
    eprintln!("Python 3.9 or newer was not found. Install Python or set PATH.");
    ExitCode::from(127)
}
