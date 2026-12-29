# CKS Model Zoo

Store model weights here. Large files are managed with Git LFS.

## Install Git LFS

```bash
sudo apt update
sudo apt install git-lfs
git lfs install
```

## Add and push models

From the repository directory, adjust the file patterns and model path as needed:

```bash
git lfs track "*.safetensors" "*.pt" "*.pth" "*.onnx"
git add .
git commit -m "Add model weights"
git push xxx
```

If model files are missing after cloning, run:

```bash
git lfs pull
```

After pushing model changes, if this repository is a submodule, commit the updated
submodule pointer in the parent repository:

```bash
git add thirdparty/model-zoo
git commit -m "Update model-zoo submodule"
git push xxx
```
