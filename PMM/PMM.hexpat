#pragma author Antonio225
#pragma description PMM Polygon Movie Maker (.pmm)
#pragma pattern_limit 0xFFFFFFFF
#pragma array_limit 0xFFFFFFFF
#pragma endian little

#include <std/io.pat>
#include <std/string.pat>




fn IsVersionNew() {
    std::string::NullString ActualMagic @ 0x00;

    if (ActualMagic == "Polygon Movie maker 0002") {
        return true;
    } else if (ActualMagic == "Polygon Movie maker 0001") {
        return false;
    }
    return false;
};
// Polygon Movie maker 0002
// Polygon Movie maker 0001



// Others

struct Color {
    float R;
    float G;
    float B;
};


struct Vec2 {
    float X;
    float Y;
};


struct Vec3 {
    float X;
    float Y;
    float Z;
};

struct Vec4 {
    float X;
    float Y;
    float Z;
    float W;
};

struct Text {
    u32 Length;
    char Characters[Length];
};

// Header

// Flags:
// 0 = Unknown
// 1 = Enabled FShadow 

struct Header {
    char Magic[30]; // "Polygon Movie maker 0002"
    
    u32 ScreenWidth;
    u32 ScreenHeight;
    
    u32 SidebarWidth; // In V1 this is the sidebar width, in V2 if the user is working in floating window, it represents the floating window sidebar width (otherwise same as V1)
    float CameraViewAngle;
    bool IsInCameraMenu;
    bool IsCameraSectionCollapsed;
    bool IsLightSectionCollapsed;
    bool IsAccessorySectionCollapsed;
    bool IsModelBoneSectionCollapsed;
    bool IsModelMorphSectionCollapsed;
    if (IsVersionNew()) {
        bool IsSelfShadowSectionCollapsed;
    }
};


Header PMM_Header @ 0x00;


struct OldModelPrePass {
    char Name[20];
};

struct ModelHeader {
    u8 Slot;
    if (IsVersionNew()) {
        u8 JPNameLength;
        char JPName[JPNameLength];
        u8 ENGNameLength;
        char ENGName[ENGNameLength];
    } else {
        char JPName[20];
    }
    char Path[256];
};


struct InterpolationCurve {
    s8 StartX;
    s8 StartY;
    s8 EndX;
    s8 EndY;
};

struct ModelBoneKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    InterpolationCurve InterX;
    InterpolationCurve InterY;
    InterpolationCurve InterZ;
    InterpolationCurve InterRotation;
    Vec3 Position;
    Vec4 Rotation;
    bool Allocated;
    if (IsVersionNew()) {
        bool DisabledPhysics;
    }
};

struct ModelMorphKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    float Value;
    bool Allocated;
};

struct ModelDispKeySelectorState {
    s32 BoneIndex;
    s32 Value; // Float???
};

struct IKBoneState {
    bool IKBoneState;
};

struct ModelIKKey<auto IKBoneCount, auto BoneOrderCount> {
    u32 Frame;
    u32 Previous;
    u32 Next;
    bool Visible;
    IKBoneState IKBoneStates[IKBoneCount];
    if (IsVersionNew()) {
        ModelDispKeySelectorState SelectorStates[BoneOrderCount];
    }
    bool Allocated;
};

struct ModelIKKeyWithIndex<auto IKBoneCount, auto BoneOrderCount> {
    s32 KeyIndex;
    ModelIKKey<IKBoneCount, BoneOrderCount> Key;
};

struct ModelBonePoseData {
    Vec3 Position;
    Vec4 Rotation;
    if (IsVersionNew()) {
        bool PhysicsDisabled;
    }
    bool PhysicsState;
    bool Selection;
};

struct ModelMorphPoseData {
    float Value;
};

struct ModelIKPoseData {
    bool Enabled;
};

struct ModelRigidBodyPoseData { // OP??
    u32 WindowStart;
    u32 WindowEnd;
    s32 LinkedModel;
    s32 LinkedBone;
};

// struct ModelBody {
//     u8 ComboSelIndex;
//     bool IsLoaded;
//     s32 SelectedBone;
//     s32 SelectedMorphEyebrow;
//     s32 SelectedMorphEye;
//     s32 SelectedMorphMouth;
//     s32 SelectedMorphOther;
//     u8 SerializedGroupCount;
//     bool Flag[SerializedGroupCount]; // Unknown, maybe instead of bool it's an enum of Bone and Morph'
//     s32 BoneListPos;
//     u32 MaxFrame;
//     // ModelBoneKey BoneKeys[BoneCount]; // We don't have this in here...
// };

struct ModelBoneIndex {
    s32 Index;
};

struct ModelName {
    u8 BoneNameLength;
    char BoneName[BoneNameLength]; // JP Name only
};

struct ModelBodyNew {
    u8 GroupCount;
    u32 BoneCount;
    ModelName Bones[BoneCount];
    u32 MorphCount;
    ModelName Morphs[MorphCount];
    u32 IKCount;
    ModelBoneIndex IKIndex[IKCount];
    u32 BoneOrderCount;
    ModelBoneIndex BoneOrderIndexes[BoneOrderCount];
    
    // V1 continuation
    u8 ComboSelIndex;
    bool IsLoaded;
    s32 SelectedBone;
    s32 SelectedMorphEyebrow;
    s32 SelectedMorphEye;
    s32 SelectedMorphMouth;
    s32 SelectedMorphOther;
    u8 SerializedGroupCount;
    bool Flag[SerializedGroupCount]; // Unknown, maybe instead of bool it's an enum of Bone and Morph
    s32 BoneListPos;
    u32 MaxFrame;
    // Frames
    ModelBoneKey BoneKeys[BoneCount];
    u32 BoneKeyIndexCount;
    ModelBoneKey BoneKeyIndexes[BoneKeyIndexCount];
    ModelMorphKey MorphKeys[MorphCount];
    u32 MorphKeyIndexCount;
    ModelMorphKey MorphKeyIndexes[MorphKeyIndexCount];
    ModelIKKey<IKCount, BoneOrderCount> IKKeyStart;
    u32 IKKeyCount;
    ModelIKKeyWithIndex<IKCount, BoneOrderCount> IKKeys[IKKeyCount];
    // Pose Datas
    ModelBonePoseData BonePoseDatas[BoneCount];
    ModelMorphPoseData MorphPoseDatas[MorphCount];
    ModelIKPoseData IKPoseDatas[IKCount];
    if (IsVersionNew()) {
        ModelRigidBodyPoseData RigidBodyPoseDatas[BoneOrderCount];
        bool PostLoadFlag; // Unknown
        float EdgeScale;
        bool ToonFlag; // Unknown
        u8 DisplayOrder; // Position in the combobox
    }
};


struct Model {
    ModelHeader Header;
    // if (IsVersionNew()) {
        ModelBodyNew BodyNew;
    // }
    // ModelBody Body; // We can't support V1 because it later asks for bone count, morph count and ik bones count which we only have in V2. In V1 you'd have to open the model to check these.'
};


struct ModelsLoaded {
    u8 SelectedModel;
    u8 TotalModelCount;
    if (!IsVersionNew()) {
        OldModelPrePass OldModels[TotalModelCount];
    }
    Model Models[TotalModelCount];
};

ModelsLoaded PMM_ModelsLoaded @ $;


struct CameraKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    float Distance;
    Vec3 Eye;
    Vec3 Target;
    if (IsVersionNew()) {
        s32 ParentModel;
        s32 ParentBone;
    }
    InterpolationCurve InterX;
    InterpolationCurve InterY;
    InterpolationCurve InterZ;
    InterpolationCurve InterRotation;
    InterpolationCurve InterDistance;
    InterpolationCurve InterViewAngle; // FOV
    bool Prespective;
    float ViewAngle; // FOV
    bool Selected;
};

struct CameraKeyWithIndex {
    u32 Index;
    CameraKey Key;
};

struct Camera {
    CameraKey StartKey;
    u32 CameraKeysCount; // Max 10.000 keys
    CameraKeyWithIndex Keys[CameraKeysCount];
    Vec3 CameraPosition;
    float ViewOffsetX;
    float ViewOffsetY;
    float CameraDistance;
    float CameraPitch;
    float CameraYaw;
    float CameraRoll;
    bool CameraPrespective;
};

Camera PMM_Camera @ $;


struct LightKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    Color Color;
    Vec3 Direction;
    bool Selected;
};

struct LightKeyWithIndex {
    u32 Index;
    LightKey Key;
};

struct Light {
    LightKey StartKey;
    u32 LightKeysCount;
    LightKeyWithIndex Keys[LightKeysCount];
    
    Color LightColor;
    Vec3 LightDirection;
};

Light PMM_Light @ $;


struct AccessoryName {
    char Name[100];
};

struct AccessoryInfo {
    u8 AccessorySlot;
    char Name[100];
    char path[256];
};

struct AccessoryKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    u8 VisibleOpacity; // If it's 1 it's visible, otherwise do (VisibleOpacity >> 1) / 100.0f 
    s32 ParentModel;
    s32 ParentBone;
    Vec3 Position;
    Vec3 Rotation;
    float Scale;
    bool ShadowEnabled;
    bool Selected;
};

struct AccessoryKeyWithIndex {
    u32 Index;
    AccessoryKey Key;
};

struct Accessory {
    u8 SelectedAccessorySlot;
    s32 DisplayObjectListScrollPosition; // float??
    u8 AccessoryCount;
    AccessoryName AccessoriesName[AccessoryCount];
    AccessoryInfo AccessoriesInfo[AccessoryCount];
    u8 AccessoryOrder;
    AccessoryKey StartKey;
    u32 AccessoryKeysCount;
    AccessoryKeyWithIndex AccessoryKeys[AccessoryKeysCount];
    
    u8 AccessoryVisibleOpacity; // If it's 1 it's visible, otherwise do (VisibleOpacity >> 1) / 100.0f
    s32 ParentModel;
    s32 ParentBone;
    Vec3 Rotation;
    float Scale;
    Vec3 Position;
    u8 ShadowEnabled;
    if (IsVersionNew()) {
        u8 AdditiveBlend;
    }
};

Accessory PMM_Accessory @ $;


enum CameraReferenceMode : u8 {
    NONE,
    MODEL_ROOT,
    SELECTED_BONE
};

enum EditMode : u32 {
    BONE,
    BONE_BOX,
    NONE,
    ROTATE,
    MOVE,
    TOOL_DRAB
};

enum ScreenCaptureMode : u32 {
    DISABLED,
    FULL_FRAME,
    CROP_FOUR_BY_THREE,
    BACKGROUND_REFRESH
};

struct Config {
    u32 SelectedFrame;
    u32 TimelineStartFrame;
    u32 TimelineLastFrame;
    EditMode SavedEditMode;
    CameraReferenceMode CameraReferenceMode;
    bool PlaybackLoopEnabled;
    bool PlaybackReturnsToStartFrame;
    bool PlaybackStartsAtCurrentFrame;
    u32 PlayStartFrame;
    u32 PlayStopFrame;
    bool WaveEnabled;
    char WavePath[256];
    float AVIOffsetX; // (double check if these are really floats and not s32)
    float AVIOffsetY; // (double check if these are really floats and not s32)
    float AVIScale;
    char AVIBackgroundPath[256];
    u32 AVIBackgroundEnabled; // Boolean as u32
    u32 PictureOffsetX; // float??
    u32 PictureOffsetY; // float??
    float PictureScale;
    char PictureBackgroundPath[256];
    bool PictureBackgroundEnabled;
    bool FPSOverlayEnabled;
    bool GroundGridEnabled;
    bool GroundShadowEnabled;
    float FPSLimit; // 1000.0f = Unlimited, 30.0f = 30FPS, everything else = 60FPS
    ScreenCaptureMode CaptureMode;
    // V1 NOTE: According to a comment in V1, some V1 related PMM files ends here.
};

Config PMM_Config @ $;


enum PlaybackPhysicsMode : u8 {
    DISABLED,
    ALWAYS,
    ON_OFF,
    TRACE // Only in V2 (it seems)
};

struct ModelSlot {
    u8 Slot;
};

struct AccessoryAdditiveBlendEnabled {
    bool AccessoryAdditiveBlendEnabled;
};

struct ModelEdgeScale {
    u32 EdgeScale;
};

bool PhysicsSectionEnabled = true;
fn DisablePhysicsSection() {
    PhysicsSectionEnabled = false;
};
bool SelfShadowPresent = true;
fn NoSelfShadowPresent() {
    SelfShadowPresent = false;
};
struct ConfigExtra<auto ModelSlotCount> {
    u32 AccessoryRenderSplitOrder;
    float ProjectedShadowAmbientIntensity;
    if (!IsVersionNew()) {
        ModelSlot ModelSlots[ModelSlotCount]; // In the code, it checks if the current "i" is not nullptr, if it is, don't read. This probably means that the total count doesn't guarantee it's the size of the slots...
        AccessoryAdditiveBlendEnabled AccessoriesAdditiveBlendEnabled[255]; // Same as above, some can be nullptr (maybe it's just to check the end of it)
        // NOTE: Some V1 PMM might end here
        
        u32 SharedEdgeScaleBits;
    }
    bool ProjectedShadowEnabled;
    // NOTE: Some V1 PMM might end here
    
    if (!IsVersionNew()) {
        ModelEdgeScale ModelEdgeScale[ModelSlotCount]; // Same as above, some can be nullptr (maybe it's just to check the end of it)
        // NOTE: Some V1 PMM might end here
        
        bool IsPhysicsSectionEnabled;
        if (!IsPhysicsSectionEnabled) {
            DisablePhysicsSection();
        }
    }
    
    if (PhysicsSectionEnabled) {
        PlaybackPhysicsMode PlaybackPhysicsMode;
        float GravityMagnitude;
        s32 GravityNoise;
        Vec3 GravityDirection;
        bool GravityNoiseEnabled;
        // NOTE: Some V1 PMM might end here
        
        if (!IsVersionNew()) {
            bool IsSelfShadowSectionPresent;
            if (!IsSelfShadowSectionPresent) {
                NoSelfShadowSectionPresent();
            }
        }
    }
};

ConfigExtra<PMM_ModelsLoaded.TotalModelCount> PMM_ConfigExtra @ $;


struct GravityKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    bool NoiseEnabled;
    s32 Noise;
    float Accelleration;
    Vec3 Direction;
    bool Selected;
};

struct GravityKeyWithIndex {
    u32 Index;
    GravityKey Key;
};

struct Gravity {
    GravityKey StartKey;
    u32 GravityKeysCount;
    GravityKeyWithIndex GravityKeys[GravityKeysCount];
};




enum SelfShadowMode : u8 {
    OFF,
    MODE1,
    MODE2
};

struct SelfShadowKey {
    u32 Frame;
    u32 Previous;
    u32 Next;
    SelfShadowMode Mode;
    float Distance;
    bool Selected;
};

struct SelfShadowKeyWithIndex {
    u32 Index;
    SelfShadowKey Key;
};

struct CameraAttachmentBasis {
    float CameraAttachment;
};

struct ModelRegistrationSlot {
    u8 Slot;
    u32 RegistrationSelection;
};

struct SelfShadowToonFlag {
    bool ToonFlag;
};

struct CameraKeyframe {
    u32 Frame;
    s32 ParentModel;
    s32 ParentBone;
};

bool IsSelfShadowContinuing = true;
fn SelfShadowEndingSoon() {
 IsSelfShadowContinuing = false;
};
bool IsModelOutlinePresent = true;
fn ModelOutlineNotPresent() {
    IsModelOutlinePresent = false;
};
bool IsBackgroundSectionPresent = true;
fn BackgroundSectionNotPresent() {
    IsBackgroundSectionPresent = false;
};
bool IsCameraSectionPresent = true;
fn CameraSectionNotPresent() {
    IsCameraSectionPresent = false;
};
bool IsAttachmentSectionPresent = true;
fn AttachmentSectionNotPresent() {
    IsAttachmentSectionPresent = false;
};
bool IsPhysicsFloorSectionPresent = true;
fn PhysicsFloorSectionNotPresent() {
    IsPhysicsFloorSectionPresent = false;
};
struct SelfShadow<auto ModelCount> {
    SelfShadowMode SelfShadowMode;
    float SelfShadowDistance;
    
    if (!IsVersionNew()) {
        SelfShadowToonFlag SelfShadowToonFlags[ModelCount]; // Has the nullptr thing so the model count might be inaccurate
        // NOTE: Some V1 PMM might end here
        
        bool SelfShadowPresent;
        if (!SelfShadowPresent) {
            SelfShadowEndingSoon();
        }
    }
    
    if (IsSelfShadowContinuing) {
        SelfShadowKey StartKey;
        u32 SelfShadowKeysCount;
        SelfShadowKeyWithIndex SelfShadowKeys[SelfShadowKeysCount];
        // NOTE: Some V1 PMM might end here
        
        if (!IsVersionNew()) {
            bool ModelOutlinePresent;
            if (!ModelOutlinePresent) {
                ModelOutlineNotPresent();
            }
        }
        
        if (IsModelOutlinePresent) {
            Color ModelOutlineColor;
            // NOTE: Some V1 PMM might end here
            
            if (!IsVersionNew()) {
                bool BackgroundSectionPresent;
                if (!BackgroundSectionPresent) {
                    BackgroundSectionNotPresent();
                }
            }
            
            if (IsBackgroundSectionPresent) {
                bool BlackBackgroundEnabled;
                // NOTE: Some V1 PMM might end here
                
                if (!IsVersionNew()) {
                    bool CameraSectionPresent;
                    if (!CameraSectionPresent) {
                        CameraSectionNotPresent();
                    }
                }
                
                if (IsCameraSectionPresent) {
                    s32 CameraParentModel; // Why are these here?
                    s32 CameraParentBone;
                    
                    if (!IsVersionNew()) {
                        if (CameraParentBone > -1 && CameraParentBone < 10000 && CameraParentModel > -1 && CameraParentModel < 1000) {
                            s32 CameraFramesCount;
                            CameraKeyframe CameraFrames[CameraFramesCount];
                            
                            s32 CameraParentModelV1; // These are basically the same as the others (frames, then current values) but only for V1.
                            s32 CameraParentBoneV1;
                        }
                        // NOTE: Some V1 PMM might end here
                        
                        bool AttachmentSectionPresent;
                        if (!AttachmentSectionPresent) {
                            AttachmentSectionNotPresent();
                        }
                    }
                    
                    if (IsAttachmentSectionPresent) {
                        CameraAttachmentBasis CameraAttachmentBasis[16];
                        bool FollowCameraEnabled;
                        bool CameraAttachmentTransformSuppressed;
                        // NOTE: Some V1 PMM might end here
                        
                        if (!IsVersionNew()) {
                            bool PhysicsFloorSectionPresent;
                            if (!PhysicsFloorSectionPresent) {
                                PhysicsFloorSectionNotPresent();
                            }
                        }
                        
                        if (IsPhysicsFloorSectionPresent) {
                            bool FloorVisible;
                            // NOTE: Some V1/V2 PMM might end here
                            
                            if (IsVersionNew()) {
                                s32 MaxFrame;
                            }
                            u8 IsModelRegistrationSlotPresent;
                            
                            if (IsModelRegistrationSlotPresent) {
                                ModelRegistrationSlot ModelRegistrationSlot[ModelCount];
                            }
                        }
                    }
                }
            }
        }
    }
};

struct GravityAndSelfShadow {
    if (IsVersionNew()) {
        Gravity PMM_Gravity;
        SelfShadow<PMM_ModelsLoaded.TotalModelCount> PMM_SelfShadow;
    } else {
        if (SelfShadowPresent) {
            SelfShadow<PMM_ModelsLoaded.TotalModelCount> PMM_SelfShadow;
        }
    }
};


GravityAndSelfShadow PMM_GravityAndSelfShadow @ $;